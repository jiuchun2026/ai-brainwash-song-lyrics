# AI 洗脑歌作词 · ai-brainwash-song-lyrics

一个可直接安装进 AI 智能体的**作词技能（Agent Skill）**：把"写一首歌"从随手生成，变成一条有访谈、有方案、有事实核查、有机器体检、有 100 分量化评分和强制重写的完整流水线。

面向 AI 圈、科技圈、模型拟人、程序员玩梗题材，也覆盖二次元、古风、说唱、DJ、摇滚、Lo-fi、童谣等十种常用曲风；最终产出可直接投喂 **Suno / Mureka / MiniMax 音乐 / 即梦音乐**。

> Phase 1 访谈 → Phase 2 方案 → Phase 3 核查 → Phase 4 填词 → Phase 5 机检 + 评分 + 重写 → Phase 6 上音工程 → Phase 7（可选）MV 交接

---

## 它解决什么问题

普通 AI 写词的通病很稳定：堆概念、套模板、副歌喊口号、强行押韵、编造事实。这个技能针对每一种病都写了对应的处方：

| 常见问题 | 本技能的解法 |
|---|---|
| 写出来像产品说明书 | 术语转生活动作；每 8 行最多 1 个规格数字，禁止连续两行出现 |
| 满篇"正确的废话"、Anime OP 模板 | 微小细节锚点法则 + 四层情绪流变，用具体物件承载大情绪 |
| 副歌记不住、口号化 | 八种副歌架构决策树；钩子锁定 3–7 字，段内重复 3–4 次且每次只变一个维度 |
| 强行押韵、唱不顺 | 十三辙、押韵六法、音步与句长、BPM×字数×时长换算、多音字与开口音处理 |
| 一眼 AI 味 | 陈词滥调黑名单 + 九种 AI 句式病 + 参数说明书规则 + 去 AI 味十二问 |
| 编造数据、乱用热梗 | 三级证据口径、七类核查清单、梗台账；待溯源内容禁止入词 |
| 改到"差不多"就交付 | 机器体检 + 100 分五维评分，不达标禁止交付，最多 3 轮手术式重写 |

---

## 核心特性

- **七阶段工作流**：每个阶段都有明确退出条件，未满足不得进入下一阶段。
- **五种入口模式**：全新创作、共创改稿、仅诊断打分、仅上音工程、续写，不必每次从 Phase 1 走起。
- **双权重五维评分**：洗脑档与深度档两套权重，总分 100；**总分 < 80 或任一单项得分率 < 60% 一律不许交付**。
- **机器体检脚本**：`scripts/lyric_lint.py` 自动检查字数、时长、韵辙、钩子、禁用词、规格数字、元叙述与格式。
- **完整方法论库**：12 篇 references（约 2600 行）+ 6 份 assets 模板，按需加载，不占满上下文。
- **十种曲风剧本**：二次元电音、叙事抒情、吐槽说唱、古风戏腔、DJ/EDM、流行摇滚、Lo-fi/R&B、电波系、童谣、群像应援。
- **多平台适配**：Suno / Mureka / MiniMax / 即梦的歌词格式、标签与 style prompt 写法；Gemini / GPT / GLM 等模型的提示词适配与审稿人机制。
- **事实与合规**：真实产品名、型号、价格、日期、圈内事件必须联网核查；红线包含不攻击个人、不涉敏感议题、不编造他人言论。

---

## 工作流一览

| 阶段 | 做什么 | 退出条件 |
|---|---|---|
| Phase 1 多维访谈 | 主题、视角、锚点、曲风、情绪方向、协作模式、目标模型、参考与雷区；一次 ≤3 问 | 关键信息明确，或用户明确"你定" |
| Phase 2 方案定稿 | 歌名、锚点设计、情绪曲线、副歌架构选型、分段字数与韵辙规划、待核查清单 | 用户确认方案 |
| Phase 3 联网核查与热梗采风 | 出现的真实名词逐条核查并分级（已核实 / 单源 / 待溯源），顺带采风最新神评 | 所有入词事实均非"待溯源" |
| Phase 4 填词创作 | 先写钩子与锚点句，再填主歌，最后 Bridge 与 Outro；每段只做一件事 | 初稿完成 |
| Phase 5 机检 + 评分 + 重写 | 跑机检脚本 → 五维打分 → 不达标选一种手术改写 | 总分 ≥80 且所有单项得分率 ≥60%，无红线 |
| Phase 6 上音工程与交付 | 歌词、Style / Exclude Prompt、自评表、备选副歌；或完整八项交付包 | 格式合规、机检 error = 0 |
| Phase 7 交接（可选） | 附定稿歌词、style prompt、BPM/调性、能量标注、核查表，交给 MV 制作技能 | 用户需要继续做 MV |

### 五种入口

| 入口 | 用户典型说法 | 从哪里开始 |
|---|---|---|
| A 全新创作 | "帮我写一首……" | Phase 1 → 7 全流程 |
| B 共创改稿 | "我写了一半，你帮我改" | Phase 5 诊断切入 |
| C 仅诊断打分 | "帮我看看这歌词怎么样" | Phase 5，不重写 |
| D 仅上音工程 | "改成能喂 Suno 的格式" | Phase 6 |
| E 续写 | "接着这个写下去" | 确认锚点后 Phase 4–6 |

### 速度分流

- 用户已授权"你定 / 直接写 / 盲测"：后台一步完成简明方案，直接进入创作，联网控制为 1–2 次精准检索，避免流程过度耗时。
- 用户未定曲风或需要共创：严格走完访谈与方案确认。

---

## 评分体系

两套权重，按歌曲定位选择；**档位由定位决定，不由心情决定**。

| 维度 | 洗脑档 | 深度档 |
|---|---:|---:|
| ① 微小细节锚点 | 20 | 25 |
| ② 情绪流变与反差 | 15 | 25 |
| ③ 副歌记忆点与反套路 | 25 | 10 |
| ④ 去 AI 味与自然度 | 20 | 20 |
| ⑤ 上音可唱性 | 20 | 20 |
| **合计** | **100** | **100** |

判定规则：**总分 ≥80，且每一维得分率 ≥60%**（25 分制 ≥15 / 20 分制 ≥12 / 15 分制 ≥9 / 10 分制 ≥6），且不触发红线，才允许交付；否则从十种手术清单中选一种重写，最多 3 轮。

八条硬性红线包括：不跳过访谈直接吐全词、不把副歌写死成单一口号套路、不写参数说明书、不写元叙述、不搬参考曲原句、不写未核实事实、不攻击具体个人与敏感议题、不谎报分数。

---

## 机器体检脚本

```bash
# 默认洗脑档
python3 scripts/lyric_lint.py lyrics.md

# 指定档位与 BPM（用于时长估算）
python3 scripts/lyric_lint.py lyrics.md --mode deep --bpm 136

# 输出 JSON 报告
python3 scripts/lyric_lint.py lyrics.md --json --out report.json
```

检查项：段落与字数、唱词单位与时长估算、字重复率、韵辙分布、钩子候选、禁用词、规格数字密度、元叙述、格式标签。

- 依赖 **Python 3.9+**；`pypinyin` 为可选依赖，缺失时自动跳过韵辙检查并在报告中注明。
- `--mode` 支持 `brainwash`（默认）/ `general` / `deep`，不同档位使用不同的阈值带。

---

## 目录结构

```
ai-brainwash-song-lyrics/
├── SKILL.md                      # 技能入口：工作流、红线、决策速查
├── README.md
├── agents/
│   ├── doubao.yaml               # 豆包平台配置
│   └── openai.yaml               # OpenAI 兼容平台配置
├── references/                   # 12 篇方法论文档
├── assets/                       # 6 份可直接套用的模板
└── scripts/
    └── lyric_lint.py             # 歌词机检脚本
```

### references（按需读取）

| 文件 | 内容 |
|---|---|
| `01-lyric-craft-core.md` | 锚点法则、情感流变、反差、意象转译、写实边界、开篇收束、段落职责、病灶速查 |
| `02-hook-and-brainworm-engineering.md` | 洗脑量化依据、钩子规格、八类记忆点、六种变奏、重复率目标带、反套路 |
| `03-rhyme-meter-singability.md` | 十三辙、押韵六法、说唱多押、音步句长、BPM×字数×时长换算、多音字、声调、开口音、中英混排 |
| `04-chorus-architecture-matrix.md` | 八种副歌架构、选型决策树、混搭规则、前摇、收束句、副歌升级 |
| `05-style-playbooks.md` | 十种曲风剧本（BPM / 结构 / 句长 / 意象 / 钩子 / 禁忌 / style 片段）+ 深度兼容表 |
| `06-reference-songs-library.md` | 8 首标杆 + 2 首补充（含实测 BPM / 调性 / 结构）+ 量化共性表 + 反面教材解剖 |
| `07-anti-ai-flavor-wordlist.md` | 陈词滥调黑名单、九种 AI 句式病、参数说明书规则、口语化表、去 AI 味十二问 |
| `08-model-adaptation-playbook.md` | Gemini / GPT / GLM 适配 + 其他模型简表 + 4 套可复制提示词模板 + 审稿人机制 |
| `09-music-model-engineering.md` | 交付三件套、格式十二条、标签清单、平台规格、style prompt 写法、实战上音小抄、排错表 |
| `10-factcheck-and-meme-ledger.md` | 三级证据口径、七类核查清单、十二个易错点、梗台账、合规边界、核查表 |
| `11-co-creation-playbook.md` | 共创六步、提问艺术、草稿诊断表、版本管理、冲突处理 |
| `12-scoring-and-rewrite-protocol.md` | 双权重五维评分、打分纪律、红线、十种手术、重写流程、交付呈现 |

### assets（模板）

| 文件 | 用途 |
|---|---|
| `interview-question-bank.md` | Phase 1 问题库与追问模板 |
| `plan-template.md` | Phase 2 方案模板（含字数预算、韵辙、核查清单） |
| `lyric-skeleton-templates.md` | 10 种曲风骨架 + 空白骨架 |
| `style-prompt-library.md` | 12 条成品 style prompt + 常见错误 |
| `deliverable-template.md` | Phase 6 交付八项模板 |
| `score-sheet.md` | 可复制的五维打分表 |

---

## 安装

本仓库遵循通用 Agent Skill 规范（`SKILL.md` + `name` / `description` frontmatter），适用于任何支持该规范的智能体平台。

```bash
git clone https://github.com/jiuchun2026/ai-brainwash-song-lyrics.git

# Claude Code（个人技能目录）
mkdir -p ~/.claude/skills
cp -r ai-brainwash-song-lyrics ~/.claude/skills/

# 豆包办公 / 其他平台：把整个目录放入对应平台的“用户技能目录”
```

也可以直接把整个目录打包上传到平台的技能库。技能按"触发描述"自动匹配，无需手动指定。

---

## 使用示例

```text
帮我写一首 AI 主题的洗脑神曲，主角是 DeepSeek，二次元电音风，要能在短视频里当 BGM
```

```text
我写了一半的歌词在下面，帮我诊断：哪里像说明书、哪里押韵硬、副歌为什么记不住
```

```text
把这首定稿歌词改成能直接喂 Suno 的格式，附上 style prompt、exclude styles 和一版 B 面风格
```

```text
给我一套 Gemini 用的作词提示词，要求它先出方案再写词，写完还要自评打分
```

---

## v3 更新

- **新增速度分流**：用户授权"你定 / 直接写 / 盲测"时跳过等待确认，避免流程过度耗时。
- **Phase 3 改为按需极速核查**：真实产品名、型号、规格、价格、日期、圈内事件必须联网核查；纯虚构场景才可跳过事实表，但机检与评分永不跳过。
- **Phase 2 方案精简**：角色小传移出必填项，方案聚焦锚点、情绪曲线、副歌架构与字数韵辙。
- **上音工程增强**：新增 Exclude styles 兜底、Suno 高级参数参考、英文词防唱歪小抄、情绪微调开关，以及"一词两吃"的 B 面换皮。
- **评分门槛统一**：由固定单项 12 分改为"单项得分率 < 60%"，兼容 25 / 20 / 15 / 10 分制。
- **机检脚本修正**：韵辙散乱按档位分级、钩子最低数量随档位、时长阈值改为约 850 唱词单位，并新增 3000 字符截断提示。

---

## 设计原则

1. **先方案，后动笔**：不访谈、不定锚点就直接吐完整歌词，写出来的必然是"正确的废话"。
2. **用微小具体的细节承载大情绪**：一个口头禅、一个数字、一个动作，比十句形容词更有记忆点。
3. **量化倒逼质量**：机检管可量化项，评分表管审美与事实，两者都过才算完稿。
4. **只借结构，不搬句子**：参考曲只提取锚点类型、情绪曲线与副歌架构编号，禁止搬运原句与核心意象。
5. **按需加载**：主流程轻量，方法与模板在需要时才读，兼顾质量与速度。

---

## 适用与不适用

**适用**：写歌 / 填词 / 作词；为音乐模型准备歌词与风格提示词；AI 圈、科技圈、模型拟人、程序员玩梗题材；对已有歌词做诊断、打分、润色、续写；与人类共创改稿；针对特定大模型适配作词提示词。

**不适用**：MV 分镜、静帧素材、抠像合成、剪辑、既有 MV 反推与梗溯源（交给 `ai-song-mv-production`，未安装时按技能内 `06` §5 降级清单交付）；音乐生成的实际执行（交给对应音乐平台工具）；纯编曲与混音工程。

---

## 声明

- 参考曲库仅用于结构与方法分析，每首引用原句不超过 1 句并注明出处，不收录完整歌词，请支持正版。
- 歌词涉及的产品、价格、版本、事件等信息需以实际核查结果为准，平台规格可能随时变化。
- 本仓库暂未声明开源许可证。如需转载、二次分发或商用，请先联系作者。

---

## English Summary

`ai-brainwash-song-lyrics` is an Agent Skill for writing Chinese song lyrics with AI. Instead of one-shot prompting, it runs a 7-phase pipeline: interview → plan → fact-checking → drafting → lint + 100-point scoring + forced rewrite → music-model engineering → MV handoff. It ships 12 methodology references, 6 templates, and a Python lyric linter covering length, rhyme, hooks, banned words, spec-number density and meta-narration. Built for AI/tech-themed brainworm songs, but supports 10 styles including narrative ballad, rap, guofeng, EDM, rock, Lo-fi and children's chant. Output is ready for Suno / Mureka / MiniMax / Jimeng.
</content>
