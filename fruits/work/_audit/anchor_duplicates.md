# 角色锚点共用关系（`anchor_audit.py` 生成的快照）

本表只记录「哪几页其实是同一张图（sha256 相同）」—— 改锚点、重出锚点时别漏掉同组的其余页。
约定（`kid-english/README.md` §5.1）：共用组的实体在 `work/characters/<id>.png`，页内是相对软链；
只被一页用的锚点留在 `work/pageNNN/character/ref.png`。

- work 根：`kid-english/batch1-mixed/work`
- 有锚点的页：104；缺锚点：0
- 共用组：3 组；独占锚点的页：46

| 组 | 张数 | 单张 | 形态 | sha256（前 8） | 页 |
|:---|---:|---:|:---|:---|:---|
| 1 | 36 | 2.08 MB | 共享软链（磁盘一份） | `f233f662` | page047_v2, page048, page049, page050, page051, page052, page053, page054, page055, page056, page057, page058, page059, page060, page061, page062, page063, page064, page065, page066, page067, page068, page069, page070, page071, page072, page073, page074, page075, page076, page077, page078, page079, page080, page081, page082 |
| 2 | 20 | 0.94 MB | 共享软链（磁盘一份） | `f4688b04` | page083, page084, page085, page086, page087, page088, page089, page090, page091, page092, page093, page094, page095, page096, page097, page098, page099, page100, page101, page102 |
| 3 | 2 | 1.14 MB | 共享软链（磁盘一份） | `7c784d7e` | page034, page034b |

⚠ 以下页的 `ref.png` 是软链（当前约定不使用软链）：page034, page034b, page047_v2, page048, page049, page050, page051, page052, page053, page054, page055, page056, page057, page058, page059, page060, page061, page062, page063, page064, page065, page066, page067, page068, page069, page070, page071, page072, page073, page074, page075, page076, page077, page078, page079, page080, page081, page082, page083, page084, page085, page086, page087, page088, page089, page090, page091, page092, page093, page094, page095, page096, page097, page098, page099, page100, page101, page102
