#!/usr/bin/env python3
"""歌词体检脚本（lyric_lint.py）

对带段落标签的歌词做确定性机检，输出 Markdown 报告（可选 JSON）。
机检只负责"可量化、可复现"的部分：字数/时长、韵辙、钩子重复、禁用词、
参数说明书数字密度、元叙述、格式规范。审美判断仍由评分表（references/12）负责。

用法：
    python3 scripts/lyric_lint.py lyrics.md
    python3 scripts/lyric_lint.py lyrics.md --bpm 172 --mode brainwash
    python3 scripts/lyric_lint.py lyrics.md --json --out report.json
    cat lyrics.md | python3 scripts/lyric_lint.py -

mode：brainwash（洗脑档，默认）/ deep（深度叙事档）/ general（通用）
依赖：Python 3.9+；pypinyin（可选，缺失时跳过韵辙检查并在报告中说明）。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict

# ----------------------------------------------------------------------------
# 规则表（与 references/07-anti-ai-flavor-wordlist.md、03-rhyme-meter-singability.md 保持一致）
# ----------------------------------------------------------------------------

SECTION_BASE_TAGS = {
    "intro", "verse", "pre-chorus", "prechorus", "pre chorus", "chorus", "post-chorus",
    "postchorus", "hook", "refrain", "bridge", "interlude", "instrumental", "break",
    "build", "build-up", "buildup", "drop", "outro", "guitar solo", "solo", "spoken",
    "rap", "final chorus", "pre-verse", "verse 1", "verse 2", "verse 3", "verse 4",
}

# 陈词滥调 / AI 味词：命中即扣分（error 级）
CLICHE_WORDS = [
    "星辰大海", "乘风破浪", "破茧成蝶", "逆流而上", "热血沸腾", "梦想启航", "扬帆起航",
    "未来的篇章", "新的篇章", "在这喧嚣", "喧嚣的世界", "时光荏苒", "岁月如歌", "岁月流转",
    "照亮前路", "奔赴山海", "不负韶华", "光芒万丈", "璀璨", "绽放", "翱翔", "征途",
    "诗和远方", "黎明前的黑暗", "风雨过后", "彩虹", "青春无悔", "初心不改", "热爱可抵",
    "永远陪你", "永远在一起", "不离不弃", "天长地久", "海枯石烂", "生生不息", "万物生长",
    "让我们一起", "我们终将", "终将", "注定", "命运齿轮", "齿轮转动", "时代浪潮", "浪潮",
    "滚滚向前", "砥砺前行", "不忘初心", "牢记使命", "星辰", "银河", "宇宙的尽头",
    "温暖的阳光", "柔软", "闪耀", "熠熠生辉", "怦然心动", "心之所向", "素履以往",
]

# AI 句式病 / 元叙述：警告级（需人工判断）
AI_PHRASES = [
    "这首歌", "本曲", "本歌", "创作说明", "歌词如下", "以下是", "作为AI", "作为一个",
    "我无法", "我不确定", "我是一名", "我的训练", "我被训练", "谨以此", "献给所有",
    "不仅", "而且", "因此", "然而", "总而言之", "换句话说", "事实上", "在这个瞬间",
    "当我们的", "让我们", "一起加油", "加油", "愿你", "愿我们", "所以说", "归根结底",
]

# 虚词收尾：不计入韵辙统计
EMPTY_TAIL = set("的了吗呢吧啊呀哦嘛呗哈嘿啦噢喔诶欸么么么")

# 参数说明书式数字：数字（阿拉伯或中文）紧邻技术名词/量级单位，或模型版本号
NUM_TOKEN = r"(?:\d+(?:\.\d+)?|[零一二两三四五六七八九十百千万亿点]{2,})"
TECH_NOUN = (r"(?:Token|tokens|参数|上下文|注意力|训练|算力|显存|芯片|维度|模型|版本|叶子|"
             r"FLOPs|flops|量化|蒸馏|榜单|排名|参数量|上下文长度)")
SPEC_UNIT_RE = re.compile(
    rf"{NUM_TOKEN}\s*(?:{TECH_NOUN}|[KMB]\b|万亿|亿)|(?:{TECH_NOUN})\s*{NUM_TOKEN}",
    re.IGNORECASE,
)
VERSION_RE = re.compile(
    r"(?:\b[GHMVv]\s?\d+(?:\.\d+)*\b)|(?:\b\d+(?:\.\d+)?\s?(?:pro|mini|flash|ultra|turbo|max|plus)\b)"
    r"|(?:\bGPT-?\d[\w.]*)|\bTop\s*\d+\b",
    re.IGNORECASE,
)
RANK_RE = re.compile(r"(?:第[一二三四五六七八九十百]+名|排名\s*第?\s*\d+)")

# 十三辙映射（pypinyin 非严格模式韵母）
RIME_MAP = {
    "a": "发花", "ia": "发花", "ua": "发花",
    "o": "梭波", "e": "梭波", "uo": "梭波",
    "ie": "乜斜", "ve": "乜斜", "üe": "乜斜", "ê": "乜斜",
    "i": "一七", "-i": "一七", "v": "一七", "ü": "一七", "er": "一七",
    "u": "姑苏",
    "ai": "怀来", "uai": "怀来",
    "ei": "灰堆", "ui": "灰堆", "uei": "灰堆",
    "ao": "遥条", "iao": "遥条",
    "ou": "由求", "iu": "由求", "iou": "由求",
    "an": "言前", "ian": "言前", "uan": "言前", "van": "言前", "üan": "言前",
    "en": "人辰", "in": "人辰", "un": "人辰", "uen": "人辰", "vn": "人辰", "ün": "人辰",
    "ang": "江阳", "iang": "江阳", "uang": "江阳",
    "eng": "中东", "ing": "中东", "ueng": "中东", "ong": "中东", "iong": "中东",
}

# 开口度（用于提示：副歌末句宜用响亮辙）
BRIGHT_RIMES = {"江阳", "中东", "发花", "遥条", "怀来"}
DIM_RIMES = {"一七", "姑苏", "乜斜"}

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
NUM_RE = re.compile(r"\d+(?:\.\d+)?")
LATIN_RE = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")
PAREN_RE = re.compile(r"[（(][^）)]*[）)]")
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
MD_RE = re.compile(r"^\s*(?:#|>|\||```|---|\*\*|-\s)")

MODE_BANDS = {
    # 模式: (字重复率下限, 字重复率上限, 钩子最少出现次数, 是否要求副歌)
    "brainwash": (0.72, 0.96, 4, True),
    "general": (0.58, 0.88, 3, True),
    "deep": (0.42, 0.72, 2, False),
}


# ----------------------------------------------------------------------------
# 解析
# ----------------------------------------------------------------------------

def count_units(text: str) -> int:
    """唱词单位：汉字 1、连续数字 1、英文单词 1。"""
    return len(CJK_RE.findall(text)) + len(NUM_RE.findall(text)) + len(LATIN_RE.findall(text))


def parse(text: str):
    sections = []
    cur = {"tag": "(无标签)", "base": "", "lines": []}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or MD_RE.match(line):
            continue
        m = re.match(r"^\[(.+?)\]$", line)
        if m:
            if cur["lines"] or cur["tag"] != "(无标签)":
                sections.append(cur)
            tag = m.group(1).strip()
            base = re.split(r"[:：/]", tag)[0].strip().lower()
            cur = {"tag": tag, "base": base, "lines": []}
            continue
        cur["lines"].append(line)
    if cur["lines"] or cur["tag"] != "(无标签)":
        sections.append(cur)
    return [s for s in sections if s["lines"] or s["tag"] != "(无标签)"]


def tail_char(line: str) -> str:
    chars = CJK_RE.findall(line)
    return chars[-1] if chars else ""


def has_pinyin() -> bool:
    try:
        import pypinyin  # noqa: F401
        return True
    except Exception:
        return False


def rime_of(ch: str) -> str:
    if not has_pinyin():
        return ""
    from pypinyin import Style, pinyin  # type: ignore
    try:
        fin = pinyin(ch, style=Style.FINALS, strict=False)[0][0]
    except Exception:
        return ""
    fin = fin.replace("ü", "v")
    return RIME_MAP.get(fin, "")


# ----------------------------------------------------------------------------
# 检查项
# ----------------------------------------------------------------------------

def lint(text: str, mode: str = "brainwash", bpm: float | None = None, cpb: float = 1.5):
    issues = []  # (level, section, line_no, msg)
    sections = parse(text)
    all_lines = [(s["tag"], i + 1, ln) for s in sections for i, ln in enumerate(s["lines"])]
    total_units = sum(count_units(ln) for _, _, ln in all_lines)
    total_lines = len(all_lines)

    def add(level, sec, lno, msg):
        issues.append({"level": level, "section": sec, "line": lno, "msg": msg})

    # 1) 段落标签
    has_chorus = False
    seen_verse = False
    for s in sections:
        base = s["base"]
        if not base:
            continue
        key = base.split()[0] if base not in SECTION_BASE_TAGS else base
        if base not in SECTION_BASE_TAGS and key not in SECTION_BASE_TAGS:
            add("warn", s["tag"], 0, f"未识别的段落标签 [{s['tag']}]，生成器可能忽略；建议用英文标准标签")
        if "chorus" in base and "pre" not in base and "post" not in base:
            has_chorus = True
            if not seen_verse and mode != "deep":
                add("warn", s["tag"], 0, "副歌出现在主歌之前，洗脑档建议先给主歌铺垫")
        if base.startswith("verse"):
            seen_verse = True
    if MODE_BANDS[mode][3] and not has_chorus:
        add("warn", "(全曲)", 0, "未检出 [Chorus] 段落；洗脑/通用档建议明确标出副歌")

    # 2) 逐行：长度、括号、emoji、禁用词、元叙述、参数数字
    spec_lines = []
    for sec, lno, ln in all_lines:
        u = count_units(ln)
        if u > 20:
            add("error", sec, lno, f"单行 {u} 单位，超过 20，生成器会压缩节奏；拆成两行")
        elif u > 16:
            add("warn", sec, lno, f"单行 {u} 单位，偏长（建议 ≤16），注意气口")
        if PAREN_RE.search(ln):
            add("warn", sec, lno, "行内含括号注释，可能被直接唱出来；改用段落标签或删除")
        if EMOJI_RE.search(ln):
            add("warn", sec, lno, "含 emoji，生成器可能忽略或唱出；请删除")
        for w in CLICHE_WORDS:
            if w in ln:
                add("error", sec, lno, f"命中陈词滥调「{w}」；换成具体动作/物件/数字")
        for w in AI_PHRASES:
            if w in ln:
                add("warn", sec, lno, f"命中 AI 句式/元叙述「{w}」；确认是否必要")
        hits = SPEC_UNIT_RE.findall(ln) or VERSION_RE.findall(ln) or RANK_RE.findall(ln)
        if hits:
            spec_lines.append((sec, lno, ln))
            add("error", sec, lno, f"出现参数/版本/榜单式数字（{', '.join(map(str, hits))}）；必须承担情绪或叙事功能，否则删除")

    # 参数数字密度：每 8 行不超过 1 个；禁止连续两行
    for i in range(1, len(spec_lines)):
        if spec_lines[i][0] == spec_lines[i - 1][0] and spec_lines[i][1] - spec_lines[i - 1][1] == 1:
            add("error", spec_lines[i][0], spec_lines[i][1], "连续两行出现规格数字，构成「参数说明书」观感")
    if total_lines and len(spec_lines) / total_lines * 8 > 1:
        add("error", "(全曲)", 0, f"规格数字密度 {len(spec_lines)}/{total_lines} 行（每 8 行 {len(spec_lines)/total_lines*8:.1f} 个），超过 1 个/8 行阈值")

    # 3) 韵辙
    rime_report = []
    pinyin_ok = has_pinyin()
    for s in sections:
        tails = []
        for i, ln in enumerate(s["lines"]):
            ch = tail_char(ln)
            if not ch:
                continue
            if ch in EMPTY_TAIL:
                add("warn", s["tag"], i + 1, f"以虚词「{ch}」收尾，不计入韵脚；确认是否有意为之")
                continue
            tails.append((i + 1, ch, rime_of(ch)))
        if not tails:
            continue
        cnt = Counter(r for _, _, r in tails if r)
        if not cnt:
            continue
        dom, dom_n = cnt.most_common(1)[0]
        share = dom_n / len(tails)
        rime_report.append({"section": s["tag"], "dominant": dom, "share": round(share, 2),
                            "distribution": dict(cnt), "lines": len(tails)})
        if len(tails) >= 4 and share < 0.4:
            lvl = "warn" if mode == "deep" else "error"
            add(lvl, s["tag"], 0, f"韵辙散乱：主辙「{dom}」仅占 {share:.0%}；{'叙事档可按需保留' if mode == 'deep' else '该段需重排韵脚'}")
        elif share < 0.6:
            add("warn", s["tag"], 0, f"韵辙偏散：主辙「{dom}」占 {share:.0%}；确认是否刻意换韵")
        if "chorus" in s["base"] and dom in DIM_RIMES:
            add("warn", s["tag"], 0, f"副歌主辙「{dom}」属闭口/撮口，末句长音不够响；可考虑换开口辙")
        if len(tails) >= 4:
            last_two = [r for _, _, r in tails[-2:]]
            if len(last_two) == 2 and last_two[0] and last_two[1] and last_two[0] != last_two[1]:
                add("warn", s["tag"], 0, f"段末两行不同辙（{last_two[0]} / {last_two[1]}），收束感偏弱")

    # 4) 重复率与钩子
    chars = [c for _, _, ln in all_lines for c in CJK_RE.findall(ln)]
    repeat_rate = 1 - (len(set(chars)) / len(chars)) if chars else 0.0
    joined = "".join(chars)
    ngram_counts = Counter()
    for n in range(3, 9):
        for i in range(len(joined) - n + 1):
            ngram_counts[joined[i:i + n]] += 1
    hooks = []
    lo, hi, min_hook, _ = MODE_BANDS[mode]
    for g, c in ngram_counts.items():
        if c < min_hook:
            continue
        if any(g in h[0] and c <= h[1] for h in hooks):
            continue
        hooks = [h for h in hooks if not (h[0] in g and h[1] <= c)]
        hooks.append((g, c))
    hooks.sort(key=lambda x: (-x[1] * len(x[0]), -x[1]))
    hooks = hooks[:5]
    # (thresholds unpacked above)
    if repeat_rate < lo:
        add("warn", "(全曲)", 0, f"字重复率 {repeat_rate:.0%} 低于 {mode} 档下限 {lo:.0%}；钩子重复不足或用词过散")
    elif repeat_rate > hi:
        add("warn", "(全曲)", 0, f"字重复率 {repeat_rate:.0%} 高于 {mode} 档上限 {hi:.0%}；注意用变奏代替复制")
    if hooks:
        top_g, top_c = hooks[0]
        if top_c < min_hook:
            add("warn", "(全曲)", 0, f"最强钩子「{top_g}」仅出现 {top_c} 次，低于 {mode} 档建议 {min_hook} 次")
        if top_c >= 12:
            add("warn", "(全曲)", 0, f"钩子「{top_g}」出现 {top_c} 次且疑似无变奏；检查是否变成机械复制")
    else:
        add("warn", "(全曲)", 0, "未检出重复 3 次以上的 3-8 字片段；缺少可记忆钩子")

    # 5) 时长估算
    duration = None
    if bpm and bpm > 0:
        sec_per_unit = 60.0 / (bpm * cpb)
        duration = {
            "bpm": bpm, "cpb": cpb,
            "seconds": round(total_units * sec_per_unit, 1),
            "range": [round(total_units * 60.0 / (bpm * 2.0), 1), round(total_units * 60.0 / (bpm * 1.0), 1)],
            "per_section": {s["tag"]: round(sum(count_units(l) for l in s["lines"]) * sec_per_unit, 1)
                            for s in sections},
        }
        if total_units > 850:
            add("warn", "(全曲)", 0, f"歌词 {total_units} 单位（约 {round(total_units * sec_per_unit)} 秒），偏长，生成器可能赶拍或截断尾段")
    if len(text) > 3000:
        add("warn", "(全曲)", 0, f"文本总字符 {len(text)} 超过 3000 字，部分平台输入框可能截断")

    errors = sum(1 for i in issues if i["level"] == "error")
    warns = sum(1 for i in issues if i["level"] == "warn")
    return {
        "mode": mode,
        "sections": [{"tag": s["tag"], "lines": len(s["lines"]),
                      "units": sum(count_units(l) for l in s["lines"])} for s in sections],
        "total_lines": total_lines,
        "total_units": total_units,
        "repeat_rate": round(repeat_rate, 3),
        "hooks": [{"text": g, "count": c} for g, c in hooks],
        "rimes": rime_report,
        "pinyin": pinyin_ok,
        "duration": duration,
        "issues": issues,
        "errors": errors,
        "warnings": warns,
        "verdict": "通过" if errors == 0 else "需修（存在 error 级问题）",
    }


# ----------------------------------------------------------------------------
# 输出
# ----------------------------------------------------------------------------

def to_markdown(rep: dict) -> str:
    out = ["# 歌词机检报告", "",
           f"- 模式：{rep['mode']}　段落：{len(rep['sections'])}　行数：{rep['total_lines']}　唱词单位：{rep['total_units']}",
           f"- 字重复率：{rep['repeat_rate']:.0%}",
           f"- 结论：**{rep['verdict']}**（error {rep['errors']} / warn {rep['warnings']}）", ""]
    out += ["## 段落与字数", "", "| 段落 | 行数 | 单位 |", "|---|---|---|"]
    for s in rep["sections"]:
        out.append(f"| [{s['tag']}] | {s['lines']} | {s['units']} |")
    out.append("")
    if rep["duration"]:
        d = rep["duration"]
        out += ["## 时长估算", "",
                f"- BPM {d['bpm']}、每拍 {d['cpb']} 字：约 **{d['seconds']} s**（按每拍 2 字 / 1 字区间 {d['range'][0]}–{d['range'][1]} s）", ""]
    out += ["## 钩子候选（重复 ≥3 次的 3-8 字片段）", ""]
    if rep["hooks"]:
        for h in rep["hooks"]:
            out.append(f"- 「{h['text']}」× {h['count']}")
    else:
        out.append("- 未检出")
    out.append("")
    out += ["## 韵辙", ""]
    if not rep["pinyin"]:
        out += ["- 未安装 pypinyin，韵辙检查已跳过（`pip install pypinyin` 后重跑）", ""]
    elif rep["rimes"]:
        out += ["| 段落 | 主辙 | 占比 | 分布 |", "|---|---|---|---|"]
        for r in rep["rimes"]:
            dist = "、".join(f"{k}{v}" for k, v in r["distribution"].items())
            out.append(f"| [{r['section']}] | {r['dominant']} | {r['share']:.0%} | {dist} |")
        out.append("")
    else:
        out += ["- 无可统计韵脚", ""]
    out += ["## 问题清单", ""]
    if not rep["issues"]:
        out.append("- 无")
    else:
        order = {"error": 0, "warn": 1}
        for i in sorted(rep["issues"], key=lambda x: (order[x["level"]], x["section"], x["line"])):
            loc = f"[{i['section']}]" + (f" 第{i['line']}行" if i["line"] else "")
            out.append(f"- **{i['level'].upper()}** {loc}：{i['msg']}")
    out += ["", "## 机检说明", "",
            "- 机检覆盖可量化项，不能替代 `references/12-scoring-and-rewrite-protocol.md` 的人工/模型评分。",
            "- error 必须修完再交付；warn 需逐条给出保留或修改的理由。", ""]
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description="歌词体检：字数/时长/韵辙/钩子/禁用词/参数数字/元叙述")
    ap.add_argument("path", help="歌词文件路径；用 - 表示从 stdin 读取")
    ap.add_argument("--mode", choices=list(MODE_BANDS), default="brainwash", help="评分档位")
    ap.add_argument("--bpm", type=float, default=None, help="目标 BPM，用于时长估算")
    ap.add_argument("--cpb", type=float, default=1.5, help="每拍字数（默认 1.5）")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    ap.add_argument("--out", default=None, help="写入文件（默认打印到 stdout）")
    args = ap.parse_args()

    text = sys.stdin.read() if args.path == "-" else open(args.path, encoding="utf-8").read()
    rep = lint(text, mode=args.mode, bpm=args.bpm, cpb=args.cpb)
    body = json.dumps(rep, ensure_ascii=False, indent=2) if args.json else to_markdown(rep)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(body)
        print(f"已写入 {args.out}")
    else:
        print(body)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
