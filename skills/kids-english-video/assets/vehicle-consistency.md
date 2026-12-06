# 车辆一致性判分：口径与用法

配套 `references/vehicle-pages.md`。**提示词只有一份来源** —— `scripts/qa_vehicle.py`
（改口径就改脚本里的 `PROMPT`，别在别处再抄一份）。本文只讲怎么用、判多少分算过。

## 1. 跨镜一致性（G3 出口判据）

```bash
python3 scripts/qa_vehicle.py --brief <W>/brief.json --storyboard <T>/storyboard
python3 scripts/qa_vehicle.py --brief <W>/brief.json --storyboard <T>/storyboard --print   # 只看上次结果
python3 scripts/qa_vehicle.py ... --sample 9 --subject "fire truck"                        # 改取样数/主体名
```

- 取样：缺省 7 张 = 首镜 + 均匀取样 + 末镜（含特写镜），一次全给视觉模型。
- 产出：`<W>/storyboard/qa_vehicle.json`（入库件），字段 `same_vehicle` / `score` / `issues` / `ok`。
- **判据：`same_vehicle=true` 且 `score ≥ 9` → 退出码 0**；不合格退出码 1，并打印每条差异。
- 主体名缺省从 `brief.title` 的括号里取（「消防车 (fire truck)」→ `fire truck`）。
- 模型对"特写镜看不到全部部件"通常会写在 `issues` 里但仍给 9 分 —— 这算过，不用重出。

## 2. 与定妆图一致性（抽查 2–3 镜）

`qa_vehicle.py` 只判"各镜彼此一致"。要确认"和定妆图是同一辆"，把定妆图 + 单张分镜一起给模型问同一组问题
（同一份提示词的口径，图 1 换成定妆图即可）。实测抽查首镜/特写/末镜三张就够。

## 3. 成片复核（G5 之后，可选）

成片按镜抽中间帧（`parts/shotNN.mp4` 各抽一张）再跑一次跨镜判分 ——
这是"观众实际看到的样子"，用来确认分镜阶段锁住的车没在生视频阶段漂掉。

```bash
ffprobe -v error -show_entries format=duration -of csv=p=0 parts/shot03.mp4   # 取时长
ffmpeg  -y -ss <dur/2> -i parts/shot03.mp4 -frames:v 1 frames/shot03.png      # 抽中间帧
```

## 4. 文字检查不要用成片

成片**一定**会被 OCR 读到烧录字幕（英/中双语都在画面里）。
"画面里有没有被生成出来的文字"只在**分镜图**和**软字幕底片**（`parts/clean/`）上查。