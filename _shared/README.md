# 混合批 batch1-mixed（现有 102 页）

**这是第一批，也是目前唯一有内容的分类。** 素材来自一张「K-科普类思维导图 102 张」PDF，
按题材覆盖 4 个系列：动物 46 页（page001–046）、水果 26 页（047–061、071–081）、
蔬菜 10 页（062–070、082）、车辆 20 页（083–102）。

**按决策：本批整体作为一个「合并分类」目录，不按题材拆。** 分拆时机＝这 102 页各自 G1–G5 全部跑完、
成片验收通过之后（见 `kid-english/README.md` §1、§8）。届时若要拆，按每页 `brief.json` 的
`series` 字段迁移（该字段目前**未写入**，是待办项，见 §11）。

## 目录

```
batch1-mixed/
  README.md        本文件
  series.yaml      ★ 系列档案（voice_ref = ref_ant.wav，qa_mode = default，车辆页单页覆盖）
  doubao/          本批的会话记录与规划
  ref/             源素材：PDF（25M）、参考视频、拆页索引 pdf_pages/（未入库，可从 PDF 重抽）
  downloads/       参考视频（25M）
  work/pageNNN/    ★ 入库件：brief.json / 剧本 / 海报 / character/ref.png / storyboard/qa.json
  work/characters/  多页共用的角色锚点实体（child-fruitveg / child-vehicle / bella-butterfly）
  tmp/pageNNN/     ★ 产物（不入库）：分镜图 / 角色三视图 / 片段 / 字幕 / 配音 / 配乐 / 成片 / 复核板
  index.html       分类看板（make_progress.py 生成，不入库；打开时把**本分类目录**交给静态服务）
  .creative-design/ 抖音封面等设计稿
  _archive/        备份 tar（如需要）
```

## 一页的两个根

**入库件（`work/pageNNN/`）** —— 不可再生，跟 git 走：

| 文件/目录 | 谁生成 | 说明 |
| --- | --- | --- |
| `pageNNN.png` | 人工（从 PDF 抽页） | ✅ **台词唯一权威** |
| `brief.json` | G1/G2（人工定稿） | ✅ G2–G5 的唯一参数来源 |
| `script*.md` / `script*.json` / `g1_review.md` / `g3_review.md` | 人工 / G1 | ✅ 手写，唯一副本 |
| `character/ref.png` | G2 | ✅ 角色身份锚点，G4 在服务器上要用。**多页共用同一角色时是相对软链** → `work/characters/<id>.png`（§5.1）；独占角色的留实体 |
| `storyboard/qa.json` | G3 质检（含 `--accept` 人工记账） | ✅ 人的决策，不可再生 |

**产物（`tmp/pageNNN/`）** —— 可重跑，`kid-english/*/tmp/` 整目录不进 git：

| 文件/目录 | 谁生成 | 说明 |
| --- | --- | --- |
| `character/{turnaround,expressions}.png` | G2 定妆三视图/表情 | ❌ 可重出 |
| `storyboard/shotNN.png` + `sheet.png` | G3 分镜图 + 拼板 | ❌ ≈6 min/页 |
| `clips/` | G4 视频片段 | ❌ 跨机交接走共享盘 |
| `parts/` `subs/` `voice/` `music/` `review/` | G5 中间产物与复核板 | ❌ |
| `final/` | G5 成片：`movie.mp4`（烧录字幕）/ `movie.mkv`（内封软字幕）/ `voice_mode.txt` | ❌ 60–75M/页 |

报告与日志：体检报告写在 `work/_audit/`（入库，`check_subs_fit.py` `report_subtitle_sync.py`
`audit_voice_cuts.py`）；`run_stage.sh` 日志在 `tmp/_batch_log/`（不入库）。
权威约定见 `kid-english/README.md` §5 与 `skills/kids-english-video/scripts/_paths.py`。

## 命令

```bash
cd <repo>
PY=kid-english/_env/.venv/bin/python
SK=kid-english/skills/kids-english-video

$PY $SK/scripts/status.py --root kid-english/batch1-mixed/work          # 单页状态表（两个根都看）
$PY $SK/scripts/make_progress.py --root kid-english/batch1-mixed/work   # 刷新看板 batch1-mixed/index.html
# 产物根缺省 <work 根>/../tmp = kid-english/batch1-mixed/tmp，可用 --tmp 覆盖

# G4/G5（缺省按唯一分类自动推断；多分类并存时加 --root）
bash $SK/scripts/run_stage.sh --stage g4 --pages page080 --jobs 3
bash $SK/scripts/run_stage.sh --stage g5 --pages page080 --tts-retries 2
```
