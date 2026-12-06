---
name: ai-brainwash-song-lyrics
display_name: "AI洗脑歌作词"
description: "专精 AI 主题二次元洗脑神曲、通用洗脑歌与深度叙事歌曲的作词技能，覆盖从多维访谈、方案定稿、联网核查与梗台账，到填词、洗脑钩子工程、押韵与可唱性、100 分量化打分与强制重写、音乐模型（Suno/Mureka/MiniMax/即梦）歌词格式与 style prompt 的完整闭环。触发场景：用户要写歌/填词/作词；要为 Suno、Mureka、MiniMax 音乐、即梦音乐准备歌词或风格提示词；要写 AI 圈、科技圈、模型拟人、程序员玩梗主题歌曲；要二次元、古风、说唱、DJ、抒情、摇滚、Lo-fi、童谣等任意曲风的歌词；要 AI 第一人称自述或人机陪伴叙事歌词；要对已有歌词做诊断、打分、润色、续写或与人类共创改稿；要针对 Gemini、GPT、GLM、Claude、DeepSeek、MiniMax、豆包等模型适配作词提示词。仅做歌词与音乐提示词，不做 MV 分镜、剪辑与既有 MV 反推（那部分交给 ai-song-mv-production）。"
---

# AI洗脑歌作词

专用于创作高传播度、强感染力、有血有肉的歌词（AI 主题二次元洗脑神曲、通用洗脑曲、AI 第一人称自述/叙事抒情曲，以及二次元、古风、说唱、DJ、摇滚、Lo-fi、童谣等曲风）。

核心追求：**用微小具体的细节承载大情绪；拒绝"Anime OP 模板"与"参数说明书"式 AI 味；不把副歌写死成单一套路；用机检 + 100 分量化评分倒逼出高质量终稿。**

## 何时使用

- 写歌 / 填词 / 作词，尤其是 AI 圈、科技圈、模型拟人、程序员玩梗主题
- 为 Suno / Mureka / MiniMax 音乐 / 即梦音乐准备歌词或 style prompt
- AI 第一人称自述、人机陪伴、深度叙事抒情歌词
- 对已有歌词做诊断、打分、润色、续写，或与人类共创改稿
- 需要针对 Gemini / GPT / GLM 等模型适配作词提示词

**不适用（交给别的技能）**：MV 分镜、静帧素材、抠像合成、剪辑、既有 MV 反推与梗溯源 → 交给 `ai-song-mv-production`；音乐生成执行（即梦）→ 交给 `dreamina-canvas-cli`；纯编曲与混音工程。

## 五种入口模式

| 入口 | 用户典型说法 | 走哪几步 |
|---|---|---|
| A 全新创作 | "帮我写一首…" | Phase 1 → 7 全流程 |
| B 共创改稿 | "我写了一半，你帮我改" | 读 `references/11`，从 Phase 5 诊断切入 |
| C 仅诊断打分 | "帮我看看这歌词怎么样" | Phase 5（机检 + 评分 + 手术建议），不重写除非用户要 |
| D 仅上音工程 | "帮我把歌词改成能喂 Suno 的格式" | 读 `references/09` + `assets/deliverable-template.md` |
| E 续写 | "接着这个写下去" | 先确认锚点/架构（Phase 2 精简版）→ Phase 4-6 |

## 核心工作流（7 阶段）

每个阶段都有**退出条件**；未满足不得进入下一阶段。

### 速度分流：标准直出 vs 完整共创（避免过度耗时）

- **用户已明确授权"你定/直接写/盲测"**：跳过等待用户确认，在后台 1 步完成简明方案后直接进入 Phase 3-6；若需要联网，控制为 1-2 次精准检索（核实信息 + 采风最新神评），不要为通用口头禅浪费十几分钟。
- **用户未定曲风或需要共创**：严格走完 Phase 1 访谈与 Phase 2 方案确认。

### Phase 1 多维访谈

- 读 `assets/interview-question-bank.md`；一次 ≤3 问，给选项 + 给默认。
- 必问三问：锚点 / 听感目标 / 雷区。
- **退出条件**：主题、视角、锚点、曲风、情绪方向、协作模式、目标模型、参考与雷区均已明确（或用户明确"你定"）。

### Phase 2 方案定稿（先方案，后查资料）

- 读 `assets/plan-template.md`，确定：歌名、锚点设计、情绪曲线、副歌架构选型与理由、分段字数与韵辙规划、待核查清单（仅在含真实事实时列出）。
- 读 `references/04`（副歌架构）、`references/05`（曲风），按需参考 `assets/lyric-skeleton-templates.md`。
- **禁止**在此阶段直接吐完整歌词。
- **退出条件**：用户确认方案（或用户授权"你定"）。

### Phase 3 联网核查与热梗采风（按需极速核查）

- **必须联网（不可跳过）**：只要歌词中出现**任何真实产品名、模型型号、硬件规格（如 8G 显存/量化格式）、价格、日期或圈内事件**，必须读 `references/10` 联网核查 1-2 次（顺便采风评论区最新神评热梗），分级记录，待溯源项禁止入词。
- **仅可跳过外部事实举证**：只有当全曲完全不碰任何真实名词（如全程只用"它"指代 AI）、纯属虚构生活场景时，才跳过事实核查表直接进入 Phase 4。**注意：Phase 5 的机检与 100 分打分重写在任何情况下都绝对不可跳过。**

### Phase 4 填词创作

按需读取：

| 文件 | 何时读 |
|---|---|
| `references/01-lyric-craft-core.md` | 每次必读（锚点、流变、反差、意象转译、段落职责） |
| `references/02-hook-and-brainworm-engineering.md` | 洗脑档必读；深度档读变奏部分 |
| `references/03-rhyme-meter-singability.md` | 每次必读（押韵、音步、字数换算、可唱性） |
| `references/04-chorus-architecture-matrix.md` | 每次必读（副歌选型） |
| `references/05-style-playbooks.md` | 按曲风读对应小节 |
| `references/06-reference-songs-library.md` | 需要对标时读；只借结构不搬句子 |
| `references/07-anti-ai-flavor-wordlist.md` | 写完初稿后必读（清扫） |
| `references/08-model-adaptation-playbook.md` | 用户指定目标模型，或需要可复制提示词时读 |

**执行要点**：

1. 先写钩子与锚点句，再填主歌，最后写 Bridge 与 Outro。
2. 每个段落只做一件事（`01` §8）。
3. 钩子 3-7 字，副歌内重复 3-4 次，每次只改一个维度（`02` §4）。
4. 每行 ≤16 字，气口 ≤1 个，数字写成可唱形式（`03`）。
5. **行业痛点白描要够毒辣**：遇到职场/技术/圈层题材时，用真实到让人血压飙升的具体操作瞬间（如“少个数字却被顺手重构三百行”“红得像事故现场”）替代笼统吐槽。
5. 写完立刻自查 `07` §6 的十二问。

### Phase 5 机检 + 量化评分 + 强制重写

1. **机检**：`python3 scripts/lyric_lint.py <歌词文件> --mode {brainwash|deep|general} --bpm {BPM}`；error 必须清零，warn 逐条说明。
2. **评分**：读 `references/12`，按档位权重填 `assets/score-sheet.md`；每维举证到行，无不可替代金句时单项得分率封顶 85%。
3. **判定**：
   - 总分 ≥80 且**所有单项得分率 ≥60%**（如 25 分制 ≥15、20 分制 ≥12、15 分制 ≥9、10 分制 ≥6）且无红线 → 进入 Phase 6。
   - 否则 → 从 `12` §5 手术清单选**一种**手术改写 → 重新机检与打分（最多 3 轮）。
4. **禁止**在未达标时交付；禁止谎报分数。
5. **退出条件**：达标，或 3 轮后如实说明卡点并给出当前最优版 + 改进项。

### Phase 6 上音工程与交付（轻重两档）

- 读 `references/09`（格式、标签、style prompt、排错）与 `assets/style-prompt-library.md`。
- **轻量默认交付（日常写歌/快速出稿）**：交付核心四件套——① 纯歌词版（可直接复制进 Suno）、② Style/Exclude Prompt 与 3 句关键演唱提示、③ 五维自评简表与机检结论、④ 1-2 版备选副歌（**严禁把参考曲的标志性短句如"再改一点点"改头换面塞进备选**，必须从本曲锚点生长）。
- **完整生产交付包（用户明确要"完整交付包"或需要 Phase 7 MV 交接）**：按 `assets/deliverable-template.md` 输出完整八项（含段落能量表、事实核查表、迭代记录与导演版标签）。
- **退出条件**：格式合规、机检 error = 0。

### Phase 7（可选）交接

用户要继续做 MV 时，附上：定稿歌词（带标签）、style prompt、目标 BPM/调性、段落能量标注、钩子位置、事实核查表，交接给 `ai-song-mv-production`。

## 决策速查

> 表中 `references/01`、`references/04` 等为简写，完整文件名见下方「参考文件导航」。

| 症状 | 读哪里 | 做什么 |
|---|---|---|
| 写出来像产品说明书 | `01` §5、`07` §3 | 术语转生活动作；删规格数字 |
| 副歌记不住 | `02` §2-§3、`04` | 重定钩子（3-7 字）并补变奏 |
| 情绪从头到尾一样 | `01` §3 | 用四层流变重排核心短句 |
| 副歌套模板 | `04` §1 决策树 | 换架构 |
| 唱不顺、吐字糊 | `03` §5-§10 | 拆行、调气口、换多音字 |
| 强行押韵 | `03` §2-§4 | 换辙或换句式 |
| 满篇 AI 味 | `07` §1-§2 | 删陈词滥调、改句式病 |
| 事实不确定 | `10` §3、§8 | 核查 / 改写 / 追问 |
| 用户要"更像参考曲" | `06` §1 | 只借结构，列差异 |
| 生成器唱不出来 | `09` §6 | 查排错表 |
| 模型输出平庸 | `08` §1、§6 | 三段式 + 可复制提示词 |

## 硬性红线

1. 不跳过访谈与方案，直接吐完整歌词。
2. 不把副歌写死成单一"3-7 字口号重复"套路。
3. 不写参数说明书（每 8 行 ≤1 个规格数字、禁止连续两行、量级 ≥ 亿 禁用）。
4. 不写元叙述（"这首歌是写给…""我无法…"）。
5. 不搬参考曲原句与核心意象。
6. 不写未核实的事实；查不到就改写或追问。
7. 不攻击具体个人，不涉敏感议题，不编造他人言论。
8. 不在评分未达标时交付，不谎报分数。

## 参考文件导航

| 文件 | 内容 |
|---|---|
| `references/01-lyric-craft-core.md` | 锚点法则、情感流变、反差、意象转译、写实边界、开篇收束、段落职责、病灶速查 |
| `references/02-hook-and-brainworm-engineering.md` | 洗脑量化依据、钩子规格、八类记忆点、六种变奏、重复率目标带、反套路 |
| `references/03-rhyme-meter-singability.md` | 十三辙、押韵六法、说唱多押、音步句长、BPM×字数×时长换算、多音字、声调、开口音、中英混排 |
| `references/04-chorus-architecture-matrix.md` | 八种副歌架构、选型决策树、混搭规则、前摇、收束句、副歌升级 |
| `references/05-style-playbooks.md` | 十种曲风剧本（BPM/结构/句长/意象/钩子/禁忌/style 片段）+ 深度兼容表 |
| `references/06-reference-songs-library.md` | 8 首标杆 + 2 首补充（含实测 BPM/调性/结构）+ 量化共性表 + 2 个反面教材解剖 |
| `references/07-anti-ai-flavor-wordlist.md` | 陈词滥调黑名单、AI 句式病九种、参数说明书规则、口语化表、去 AI 味十二问 |
| `references/08-model-adaptation-playbook.md` | Gemini/GPT/GLM 适配 + 其他模型简表 + 4 套可复制提示词模板 + 审稿人机制 |
| `references/09-music-model-engineering.md` | 交付三件套、格式十二条、标签清单、平台规格（Suno/Mureka/MiniMax/即梦）、style prompt 写法、排错表 |
| `references/10-factcheck-and-meme-ledger.md` | 三级证据口径、七类核查清单、十二个易错点、梗台账、合规边界、核查表 |
| `references/11-co-creation-playbook.md` | 共创六步、提问艺术、草稿诊断表、版本管理、冲突处理 |
| `references/12-scoring-and-rewrite-protocol.md` | 双权重五维评分、打分纪律、红线、十种手术、重写流程、交付呈现 |

## 资产与脚本

| 文件 | 用途 |
|---|---|
| `assets/interview-question-bank.md` | Phase 1 问题库与追问模板 |
| `assets/plan-template.md` | Phase 2 方案模板（含字数预算、韵辙、核查清单） |
| `assets/lyric-skeleton-templates.md` | 10 种曲风骨架 + 空白骨架 |
| `assets/style-prompt-library.md` | 12 条成品 style prompt + 常见错误 |
| `assets/deliverable-template.md` | Phase 6 交付八项模板 |
| `assets/score-sheet.md` | 可复制的五维打分表 |
| `scripts/lyric_lint.py` | 歌词机检：字数/时长/韵辙/钩子/禁用词/规格数字/元叙述/格式 |

**脚本用法**：

```bash
python3 scripts/lyric_lint.py lyrics.md                      # 默认洗脑档
python3 scripts/lyric_lint.py lyrics.md --mode deep --bpm 136
python3 scripts/lyric_lint.py lyrics.md --json --out report.json
```

依赖 Python 3.9+；`pypinyin` 可选（缺失时跳过韵辙检查，报告里会说明）。

## Gotchas

- **不要一上来就吐完整歌词**：跳过访谈、锚点与核查，写出来的必然是"正确废话"。
- **不要一刀切禁止 AI 自述**：《世界还在写》《豪猫！》都是顶级 AI 自述；该杀的是"没有灵魂的参数说明书"。
- **不要用"诚实"当借口堆免责声明**：角色是 AI 时，自我怀疑可以是情绪，说明文不是。
- **不要把参考曲当模板抄**：只借锚点类型、情绪曲线与副歌架构编号。
- **不要把平台限制当永久事实**：数值会变，交付前看实际计数器。
- **不要把深度与洗脑对立**：先选档位（`12` §1），再按对应权重打分。
