# X 发帖文案（2026-12-06）

仓库：https://github.com/JerryChia/ai-cartoon-kidenglish

## 数据（发帖可引用）

| 指标 | 数值 |
|---|---|
| 已入库页数 | 129 页（103 页已成片 + 26 页字母剧本） |
| 成片集数 | 103 集（动物 47 / 水果 27 / 蔬菜 9 / 交通工具 20） |
| 镜头总数 | 2,246 个 |
| 成片总时长 | 约 98 分钟（每集 57 秒，18–21 镜） |
| 分辨率 | 1344×768，h264 + aac |
| 全流程耗时 | 每页 30–90 分钟（G4 片段 15–70 min，G5 合成 7–20 min） |
| 质检 | 93 页 G1–G5 + 逐镜质检全过 |

---

## 一、中文主贴（配 1 张图：page-board.png）

```
一个人 + 一条 AI 流水线，做了 103 集幼儿英语启蒙动画。

每集 57 秒、18–21 个镜头，从剧本 → 角色定妆 → 分镜 → 视频片段 → 字幕/配音/配乐/合成，全自动。
2246 个镜头、98 分钟成片。

代码、剧本、提示词全部开源 👇
```

## 二、中文 Thread（接在主贴后）

**2/ 做法**
```
G1 剧本（LLM 拆 18–21 镜，卡死 57 秒）
G2 角色定妆（文生图，一页一张锚点，全片唯一角色）
G3 逐镜分镜（qwen-image，带角色参考图）
G4 图生视频（h3-ref2v，每镜 2.2–3.4 秒）
G5 字幕烧录 + F5 克隆配音 + 配乐 + 合成

每页 30–90 分钟，全流程脚本化。
```

**3/ 效果**
```
动物 47 / 水果 27 / 蔬菜 9 / 交通工具 20 全部成片
字母 26 页剧本就绪
93 页过了 G1–G5 + 逐镜质检

每页一个看板：剧本/角色/分镜/片段/成片五阶段状态一目了然，
改哪一镜、哪句配音被切，都能定位。
```

**4/ 开源**
```
仓库：github.com/JerryChia/ai-cartoon-kidenglish

含：103 页 brief + 剧本 + 海报 + 角色锚点 + 质检记录
    全流程 skill（脚本 / 方法论文档 / 提示词模板）
    看板与逐镜审查页

产物、模型、凭据不入库。
```

---

## 三、English version（主贴）

```
I built an AI pipeline that turns one illustrated poster into a 57-second kids' English cartoon — fully automated:

script → character sheet → storyboard → video clips → subtitles + cloned voice + BGM

103 episodes · 2,246 shots · 98 minutes of finished video.

Open source 👇
```

## English thread

**2/**
```
Pipeline:
G1 script (LLM, 18–21 shots, hard-capped at 57s)
G2 character sheet (one identity anchor per page)
G3 storyboard (text-to-image, with character ref)
G4 image-to-video (2.2–3.4s per shot)
G5 burned-in subtitles + cloned TTS + BGM + assembly

30–90 min per episode.
```

**3/**
```
Results: 103 episodes done (animals 47 / fruits 27 / vegetables 9 / vehicles 20),
93 of them passed every stage + per-shot QA.
1344×768, 57s each, with a dashboard per page showing all five stages.
```

**4/**
```
Repo: github.com/JerryChia/ai-cartoon-kidenglish

103 briefs + scripts + posters + character anchors + QA logs,
the full pipeline skill (scripts, methodology, prompt templates),
plus the dashboards and per-shot review pages.

No models, assets or credentials in the repo.
```

---

## 四、配图建议（按顺序）

1. `docs/images/page-board.png` —— 逐页看板（最能说明"一条流水线五阶段"）
2. `docs/images/series-index.png` —— 五个系列 + 完成度
3. `docs/images/review.png` —— 逐镜改前/改后审查（体现质量闭环）

可选加一张：任意一集成片的 20–30 秒片段（X 原生视频播放量更好）。本地 `tmp/` 已删，
需要从网盘取包解出来。

## 五、Hashtags

```
#AIGC #TextToVideo #AI #OpenSource #LLM #KidsEducation
```

## 六、发帖前检查

- 仓库已公开：https://github.com/JerryChia/ai-cartoon-kidenglish （已确认可访问）
- 截图里不含账号、路径、内网地址（已做过敏感信息清理）
- 中文主贴约 100 字（X 权重约 200），未超 280