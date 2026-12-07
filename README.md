# ai-cartoon-kidenglish

用一条 AI 流水线批量生产**幼儿英语启蒙动画短片**：每页一张海报，产出一条 57 秒、18–21 个镜头的成片。

剧本 → 角色定妆 → 分镜 → 视频片段 → 字幕/配音/配乐/合成，五个阶段全部脚本化，可断点续跑、可逐镜返工。

## 进度

**已产出 103 集**（动物 47 · 水果 27 · 蔬菜 9 · 交通工具 20），共 1,934 个镜头、约 102 分钟成片；字母系列 26 页剧本初稿就绪（312 镜）。

| 系列 | 页数 | 剧本 G1 | 成片 G5 | 备注 |
|---|---|---|---|---|
| `animals/` 动物 | 47 | 45 | 47 | page001/002 未做分镜质检，page034/034b 缺剧本 |
| `fruits/` 水果 | 27 | 27 | 27 | 全部完成 |
| `vegetables/` 蔬菜 | 9 | 9 | 9 | 全部完成 |
| `vehicles-transport/` 交通工具 | 20 | 20 | 20 | 6 页共 15 镜待补拍 |
| `alphabet/` 字母 | 26 | 26（初稿） | — | 只有 `script.md`，未定稿到 `script_v2.md` |
| `numbers/` `insects/` `dinosaurs/` | — | — | — | 规划中，未开工 |

> 规划过 8 个系列（字母 / 数字 / 动物 / 水果 / 蔬菜 / 昆虫 / 交通工具 / 恐龙），
> 目前真正产出的是上表前 4 个；字母只到剧本，数字 / 昆虫 / 恐龙还没开始。

## 界面预览

**逐页看板**：左侧页码列表，右侧 G1–G5 分阶段详情（剧本 / 角色 / 分镜 / 片段 / 成片）

![逐页看板](docs/images/page-board.png)

**系列索引**：每个系列一张卡，带完成度

![系列索引](docs/images/series-index.png)

**逐镜审查**：改前 / 改后对比，带反馈时间点

![逐镜审查](docs/images/review.png)

## 目录结构

```
.
├── animals/ fruits/ vegetables/ vehicles-transport/   已成片的 4 个系列
├── alphabet/ numbers/ insects/ dinosaurs/             其余系列
├── skills/          全流程 skill：脚本 + 方法论文档 + 提示词模板
├── _shared/         跨系列共用：定妆图、审查页、源素材索引
└── docs/            截图、契约文档、发帖文案
```

每个系列下：

```
<系列>/work/pageNNN/         入库件（进 git）
    brief.json               分镜脚本（镜头数 / 时长 / 景别 / 台词）
    script.md script_v2.md   剧本
    pageNNN.png              原始海报（字幕照抄它）
    character/ref.png        角色身份锚点
    storyboard/qa.json       逐镜质检结论
```

产物（分镜图、视频片段、配音、配乐、成片）落在 `tmp/<系列>/pageNNN/`，不入库。

## 流水线

| 阶段 | 做什么 | 工具 |
|---|---|---|
| G1 剧本 | 拆 18–21 镜，时长精确卡到 57 秒 | LLM |
| G2 角色定妆 | 三视图 + 九宫格表情 + 单角色锚点 | 文生图 |
| G3 分镜 | 逐镜出图，带角色参考图 + 唯一性护栏 | qwen-image |
| G4 片段 | 每镜 2.2–3.4 秒图生视频 | h3-ref2v |
| G5 成片 | 烧录双语字幕 + 克隆配音 + 配乐 + 合成 | F5-TTS + ffmpeg |

每页 30–90 分钟（G4 15–70 min，G5 7–20 min）。

## 关键约定

- 每片 18–21 镜，`sum(duration)` 精确 57 秒（上限 60 秒）
- 全片只出现一个角色；不出现人类、第二只动物、文字/地图/招牌
- 字幕逐字照抄海报（英/中），只加分句标点
- 每页必写矛盾清单、屏幕方向锁定、知识点覆盖核对
- 逐镜质检不过就重出，不将就

## 快速上手

```bash
# 需要本机环境：python + 生图/生视频网关 + TTS（均不入库）
PY=.../kid-english/_env/.venv/bin/python

$PY skills/kids-english-video/scripts/status.py --root fruits/work          # 看每页进度
$PY skills/kids-english-video/scripts/make_progress.py --root fruits/work   # 生成系列看板
bash skills/kids-english-video/scripts/run_stage.sh --stage g4 --pages page050 --root fruits/work
bash skills/kids-english-video/scripts/run_stage.sh --stage g5 --pages page050 --root fruits/work
```

生图/生视频网关的地址与 token 走本地配置（`skills/kids-english-video/macey-skill-config.yaml` 只有 schema），
TTS 模型与 venv 同样不入库。

## 更多

- 完整契约（目录规则、skill 复用、单页契约、入库规则、8 系列规划）：[`docs/contract.md`](docs/contract.md)
- 方法论文档：`skills/kids-english-video/references/`
- X 发帖文案：`docs/x-post.md`