# 恐龙系列 Dinosaurs（`dinosaurs/`）

**状态：空壳，未开工。** 优先级 #8｜分类：B. 认知实物类｜首季计划集数：约 10–12 集（热门恐龙约 8–10 种 + 复习）

- 一句话定位与教学点：见仓库 `doubao/系列与分类规划.md` §四
- 每集大致内容：一种恐龙 → 英文名 + 体型/大与小对比 → 趣味情节 → 跟读复习
- **开工前要补**（见 `kid-english/README.md` §3.2）：
  - `series.yaml` 的 `character_kind` / `qa_mode` / `guard` / `voice_ref`（当前是占位值）
  - 本分类的**源素材**（海报/分页索引）→ 放 `ref/`，并在 `source_index` 指过去
  - `README.md` 的目录契约补充（若有本分类特有约定）

## 目录

```
dinosaurs/
  README.md      本文件
  series.yaml    ★ 系列档案（skill 靠它区分题材）
  doubao/        本分类的规划、会话记录
  ref/           源素材（海报页图 / 索引）
  downloads/     参考视频
  work/pageNNN/  入库件：brief.json / 剧本 / 海报 / character/ref.png / storyboard/qa.json
  tmp/pageNNN/   产物（不入库）：分镜图 / 角色三视图 / 片段 / 字幕 / 配音 / 配乐 / 成片
  index.html     分类看板（make_progress.py 生成，不入库）
  _archive/      复核板、备份、旧版本
```
