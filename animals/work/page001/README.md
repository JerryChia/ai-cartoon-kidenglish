# page001 · 猫（cat）

> **技术验证原型**：page001 是本项目最早跑通全链路（G1→G5）的验证作品，用的还是旧流程。
> 产物原先散落在仓库根目录，2026-10-15 按 page002 起的目录口径收进本目录，未改动任何产物内容。

## 与新流程（page002 起）的差异

| 项 | page001（旧） | page002 起（现行） |
|:---|:---|:---|
| 主角 | Momo（银虎斑小猫），无护栏硬约束，画面里出现过蝴蝶 | 硬护栏：全片只允许一个角色 |
| 剧本 | `script.md`(v0/18镜) → `script_v1.md`(v1/19镜) → `script_v2.md`(v2/21镜) | 直接出 `script_v2.md` |
| `brief.json` | **回溯还原**（见文件内 `_note`），当年没有 G1 正式产出 | G1 正式产出 |
| 分镜图 | 每镜硬编码在 `_archive/tools/gen_storyboard.py`，无 `scene/motion` 分离 | 由 `brief.json` 的 `scene` 驱动 |
| 逐镜体检 | **无** `storyboard/qa.json` | `qa_storyboard.py` 逐镜体检 |
| 生视频 | 首帧 + **下一镜首帧当尾帧**双图锚定（**已废弃**，硬切会拖构图，见 `pitfalls.md` #5） | 单首帧锚定 |
| 字幕 | `subs/shotNN.png` 逐镜叠图，**烧录**进成片；无 `.ass` | `subs/movie.ass` 软字幕 + `final/movie.mkv` |
| 成片 | `final/movie.mp4`（57.17s，无软字幕轨） | `movie.mp4` + `movie.mkv` |

## 目录对照

| 本目录 | 原位置 | 说明 |
|:---|:---|:---|
| `script.md` / `script_v1.md` / `script_v2.md` | 根目录 `猫主题分镜脚本_修订版.md` 等 | v0 / v1 / v2 三代剧本 |
| `docs/` | 根目录 3 份 md | 复刻方案、方案审查意见、分镜连贯性检测报告 |
| `character/{turnaround,expressions,ref}.png` | 根目录 `character/momo_*.png` | 角色三图（原命名带 `momo_` 前缀） |
| `storyboard/shot01–21.png` + `sheet.png` | 根目录 `storyboard/`（板名 `storyboard_sheet.png`） | 21 镜分镜图 + 分镜板 |
| `storyboard_v1/` | 根目录 `storyboard_v1/` | v1（19 镜）版分镜图，留底 |
| `clips/shot01–21.mp4` | 根目录 `clips/` | 原始片段（未裁剪，成片时才切到目标时长） |
| `parts/` + `final/movie.mp4` | 根目录 `parts/`、`final/momo_57s.mp4` | 拼接与成片 |
| `subs/`、`voice/`、`music/bgm.wav` | 根目录同名目录 | 字幕叠图 / 配音 / 配乐 |
| `review/` | 根目录 `review/`（`all_clips_sheet.png` → `all_clips.png`） | 复核图 |
| `_archive/tools/` | 根目录 `tools/` | 旧流程生成脚本（硬编码 Momo 与 21 镜 prompt），已被 `skills/kids-english-video/scripts/` 取代 |
| `_archive/{clips_test,voice_demo}/` | 根目录同名目录 | shot15 试跑片段、配音候选试听 |

`brief.json` 的 `duration` 是**成片里该镜的时长**（= `script_v2.md` 分镜表），与 `clips/` 里未裁剪的原始片段时长不同属正常。