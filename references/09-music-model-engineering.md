# 09 音乐模型工程：歌词格式、标签与 style prompt

> 本文件解决"歌词写得再好，生成器唱不出来"的问题。配套：`03`（可唱性）、`05`（曲风 tags）、`assets/style-prompt-library.md`（成品库）。
> **所有平台限制都会变**：本文件数值检索于 2026-12，交付前以实际页面的字符计数器为准。

## 目录

- [1. 交付三件套](#1-交付三件套)
- [2. 歌词格式十二条](#2-歌词格式十二条)
- [3. 段落标签清单](#3-段落标签清单)
- [4. 平台规格速查](#4-平台规格速查)
- [5. Style Prompt 写法](#5-style-prompt-写法)
- [6. 上音排错表](#6-上音排错表)
- [7. 换模型时的迁移注意](#7-换模型时的迁移注意)

---

## 1. 交付三件套

每次交付必须给三样东西（模板见 `assets/deliverable-template.md`）：

1. **纯歌词版**：可直接复制进歌词框，只有段落标签 + 歌词，无注释、无 Markdown。
2. **段落能量标注版**：给编曲/剪辑看的，每段标能量档与语气提示（不进歌词框）。
3. **Style Prompt**：英文 8-12 个 tag，顺序固定（§5），附 1 个备选。

---

## 2. 歌词格式十二条

1. 段落标签**单独一行**，用英文方括号：`[Verse 1]`、`[Chorus]`。
2. 重复段落要**编号**：`[Verse 1]` / `[Verse 2]`、`[Chorus 1]` / `[Chorus 2]`。
3. **不要在歌词里写括号注释**（会被唱出来）；编曲提示写在段落标签里或 style prompt 里。
4. 每行 **≤16 字**（硬上限 20 字，超过会被压缩节奏）。
5. 标点 = 气口：逗号、句号、感叹号都会影响断句；不要整行无标点。
6. **禁止** emoji、Markdown 符号、HTML、书名号、破折号、省略号、斜杠。
7. **禁止**在歌词里写"（吉他 solo）""（音乐渐弱）"这类指示 → 改用 `[Instrumental]`、`[Guitar Solo]`、`[Break]`。
8. 一段以中文为主，英文只做钩子或专有名词；一行内中英切换 ≤1 次。
9. 多音字放进完整句子（提供上下文能显著提高正确率），或直接换词。
10. 数字写成可唱形式（三千四、七小时零一分），不要写 `3400`、`7:01`、`2K`。
11. 同一段内不要混用全角/半角标点。
12. 总字符控制在 3000 以内最稳（见 §4）。

---

## 3. 段落标签清单

**通用标签（各平台基本都认）**：

| 标签 | 作用 | 备注 |
|---|---|---|
| `[Intro]` | 前奏 / 念白开场 | 可写 `[Intro: spoken]` |
| `[Verse]` / `[Verse 1]` | 主歌 | 叙事段 |
| `[Pre-Chorus]` | 副歌前摇 | 积蓄张力 |
| `[Chorus]` | 副歌 | 钩子所在 |
| `[Post-Chorus]` | 副歌后补充 | 可放拟声或口号 |
| `[Bridge]` | 桥段 | 转折 |
| `[Interlude]` | 间奏 | 无人声 |
| `[Instrumental]` | 纯器乐 | 明确无人声 |
| `[Break]` | 停顿 / 抽空 | 制造反差 |
| `[Build]` / `[Build-up]` | 铺垫上升 | EDM 用 |
| `[Drop]` | 高潮 | EDM 用 |
| `[Guitar Solo]` / `[Solo]` | 独奏 | |
| `[Outro]` | 尾奏 | 收束 |

**参数化标签**（部分平台支持，把提示写在标签里）：

```
[Verse: whispered vocals, acoustic guitar only]
[Chorus: layered vocals, full band, anthemic]
[Bridge: music softens, piano only]
```

**纪律**：

- 标签是"信号权重"，不是硬开关——它影响段落身份与能量，但不保证结果。
- 行内标签（写在歌词中间）通常被忽略，不要用。
- 不确定的标签不要用（可能整段被跳过），用通用标签最稳。

---

## 4. 平台规格速查

> 检索于 2026-12，以官方页面/文档为准；超限时按"精简"而不是"截断"处理。

| 平台 | 当前模型 | 歌词上限 | Style 上限 | 关键要求 |
|---|---|---|---|---|
| **Suno** | v6（2026-09-09 起为唯一可选模型） | 5000 字符（实践甜点 ≈3000，约 40-60 行） | 1000 字符（Exclude 1000） | **必须开 Custom Mode**；歌词框只放歌词；旧版 v4/v3.5 为 3000 / 200 |
| **Mureka** | mureka-music-v9 | 5000 字符 | 1024 字符 | 支持 `[Intro][Verse][Pre-Chorus][Chorus][Bridge][Outro]`；可选 `gender`（female/male）；一次可出 1-3 首 |
| **MiniMax 音乐** | music-3.0 / music-2.6（API） | 10–1000 字符（偏短，需出精简版） | 2000 字符 | 结构标签 `[Intro][Verse][Pre Chorus][Chorus][Interlude][Bridge][Outro]`；music-1.5 为 10–600 字符；API 与产品端限制可能不同 |
| **即梦（Dreamina）** | 见技能 | 见技能 | 见技能 | 走本机 `dreamina-canvas-cli` 技能，不在此重复 |

**Suno 实战要点**：

- Style 字段虽然能写 1000 字符，但**前 120-150 字符权重最高**，关键项（流派、情绪、人声）放最前。
- 8-12 个 tag 是甜点，超过 20 个会被稀释。
- 歌词超过 3000 字符容易被"赶拍"或尾段被截断 → 精简，而不是压缩行距。
- 行数预算参考：2 分钟 ≈ 28 行英文（中文约 30-45 行），3 分钟 ≈ 42 行英文（中文约 45-60 行）。
- "歌词被忽略"最常见原因是**没开 Custom Mode**或**没加结构标签**。

---

## 5. Style Prompt 写法

**公式**（顺序固定，前面的权重更高）：

```
{流派 + 子流派}, {情绪 / 能量}, {配器}, {人声质感}, {制作 / 混音}, {BPM}
```

**规则**：

- 8-12 个 tag，逗号分隔，**不要写完整句子**。
- 不要把结构提示（verse-chorus）写进 style（部分平台有效但权重低），结构交给段落标签。
- BPM 写一个主值；需要时补"half-time / double-time"。
- 人声必须写（不写容易变成纯音乐）。
- 禁止：超过 20 个 tag、抽象形容词堆叠（beautiful, amazing）、与歌词语言冲突的语种提示。

**成品示例**（更多见 `assets/style-prompt-library.md`）：

| 用途 | Style Prompt |
|---|---|
| 二次元洗脑 | `upbeat J-pop idol pop, energetic, bright synth lead, drum machine, bell arpeggios, cute female vocal, layered chorus vocals, catchy call-and-response hook, 172 BPM` |
| 深度叙事 | `folk-pop, healing ballad, warm nostalgic, piano, acoustic guitar, soft strings, gentle female vocal, quiet intro building to warm chorus, 136 BPM` |
| 吐槽说唱 | `melodic trap, playful sarcastic, 808 sub bass, rolling hi-hats, male rap vocal with melodic hook, punchy, 140 BPM` |
| 古风戏腔 | `Chinese guofeng pop, melancholic yet warm, guzheng, dizi, pipa, opera-style female vocal with falsetto, cinematic strings, 100 BPM` |
| EDM 蹦迪 | `future bass, festival energy, sidechained supersaws, vocal chops, bright drop, female vocal, short catchy drop hook, 150 BPM` |
| 群像应援 | `anthemic idol pop, uplifting, big group chorus, claps, bright synths, call-and-response, layered vocals, 150 BPM` |

---

## 6. 上音排错表

| 症状 | 原因 | 修法 |
|---|---|---|
| 歌词完全没被唱（唱的是别的词） | 没开 Custom Mode / 没加标签 | 开 Custom Mode，歌词只放歌词框，每段加标签 |
| 尾段或末副歌被截断 | 超字符上限 | 精简到 3000 字符内；或分段生成后拼接 |
| 吐字糊、发音怪 | 中英频繁切换 / 多音字 / 行太长 | 一段一种语言；多音字换词；拆行 |
| 把注释唱出来 | 歌词里有括号 | 删括号，改用标签 |
| 副歌不炸、能量平 | 缺 Pre-Chorus 或没写能量提示 | 加 `[Pre-Chorus]`；在标签里写 `anthemic, full band` |
| 风格跑偏 | style 太长或顺序错 | 压到 8-12 tag，流派与情绪放最前 |
| 变成纯音乐 | 没写人声 | style 里明确写 `female vocal` / `male vocal` |
| 段落顺序被重排 | 标签不标准或行内标签 | 用标准英文标签，标签单独一行 |
| 重复段每次唱得不一样 | 段落没编号 | 用 `[Chorus 1]` `[Chorus 2]`；或直接复制同一段文本 |
| 钩子被唱得很快听不清 | 钩子末字不在强拍 / 行内字太密 | 钩子末字放句尾；钩子行 ≤8 字；前留气口 |
| 多音字读错 | 单独出现缺上下文 | 放进完整句子，或换同义字 |
| 拟声词被唱得尴尬 | 拟声词太长或太抽象 | 用 1-2 字拟声（咚、叮、喵），并配节奏 |

---

## 7. 换模型时的迁移注意

| 从 → 到 | 要改什么 |
|---|---|
| Suno → Mureka | 歌词基本通用；prompt 压到 1024 字符内；补 `gender`；标签集略收窄 |
| Suno → MiniMax API | 歌词必须精简到 1000 字符内（通常只留主歌 + 副歌 + 桥段）；prompt ≤2000 |
| 任意 → 即梦 | 按 `dreamina-canvas-cli` 技能的要求重排输入；先读该技能 |
| 旧版 Suno → v6 | 字符上限放宽，但仍建议 ≤3000；style 前置权重规则不变 |

**通用原则**：换平台后先跑一次**短测试**（只放主歌 + 副歌），确认吐字与能量，再跑全曲。

---

## 8. 实战上音小抄与“一词两吃”B 面换皮（来自盲测最佳实践）

交付时附带以下轻量小抄，能大幅提升用户一次出歌成功率：

1. **Exclude styles 必填兜底**：主动给出排除标签（如 `female vocal, rap, heavy metal, distortion, autotune`），防止生成器串台或乱加电音失真。
2. **Suno 高级参数参考**：日常叙事/流行建议 `Weirdness 15–25%`、`Style Influence ~60%`；太短用 Extend 续最后一段。
3. **英文术语防唱歪小抄**：中文歌里的英文词（如 `bug`、`git reset --hard`）Suno 偶尔会念成怪音，顺手给一个同音/口语替身（如 `bug` → `「八哥」`、`git reset --hard` → `「把所有改动 一键还原」`）。
4. **情绪微调开关**：副歌太平可加感叹号（`越改越崩！`）；想破防可在最后一遍副歌前加 `[Whisper]`。
5. **B 面换皮 Style Prompt**：同一套词附赠 1 条气质截然不同的 B 面 Style（例如 A 面是 `92 BPM 华语城市民谣`，B 面给 `104 BPM 80s City Pop`），让用户零成本抽两组完全不同氛围的盲盒。
