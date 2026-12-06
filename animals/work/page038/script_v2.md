# 《小灰狼 Lobo》分镜脚本 · v2（连贯性修订版）

> 依 `skills/kids-english-video`（**G1：剧本审查 + 连贯性检测**）重写，替换 `pages/page038/script.md`（旧 18 镜草稿，保留不删）
> 原型：`pages/page038/page038.png`「36 关于狼可以教的英语」（8 个句块 / **9 句英文**）
> 主角：**小灰狼 Lobo**（单独出场）｜风格：**C · 2D+3D 混合**｜生视频：内网 `h3-ref2v`
> 总时长：**57.0 秒 / 20 镜**（每镜 2.4–3.2s，均值 2.85s）｜上限 60s

---

## 一、相对 v1 的改动（审查与矛盾清单）

| # | 类型 | 问题 | 采纳方案 | 处理 / 代价 |
|:--:|:--:|:---|:---|:---|
| 1 | **阻断（已处理）** | 旧稿 S06「画面拉开，这只狼身后还跟着好几只狼」、S07「一只体型最大的狼走到狼群前方」、S09「狼群散开包抄」、S10「狼群同时冲出」、S14「其他狼也跟着仰头」——**全片需要一整群狼**，直接违反「全片只有一个角色、无第二只动物」 | 按**单角色口径**：主角只保留**一只**小灰狼 Lobo。`packs` 句落在**雪地上的一串串狼足迹 + 巢穴口**（S10 空镜），`work together` 句落在**它自己压低身形的合作捕猎预备姿态 + 前方汇聚的三条足迹**（S11），`alpha wolf` 句落在**它自己站上岩顶的领头姿态**（S07），`howl` 句落在**它自己仰头长嗥**（S12） | 字幕逐字不动、画面只有一只狼；**代价**：字幕讲「狼群 / 一起合作」，画面是同一条狼与足迹，**字幕—画面不完全对齐**（同 page031「雌孔雀句落在同一只雄孔雀身上」口径） |
| 2 | **阻断（已处理）** | 旧稿 S08「远处林间出现一只鹿」、S11「狼群把鹿围在中间」、S12「鹿逃走了」、S17「一只小狼崽从树后跑出来」、S18「狼群和小狼」——**鹿 + 小狼 + 狼群**三处第二只动物，且捕猎围堵镜头对儿童片偏血腥 | 鹿 / 兔子 / 小狼**全部删除**；`run fast / very smart when catching their prey` 句落在**它自己全速奔跑（S08）+ 低头读足迹的潜行追踪（S09）**，`scene` 里显式写明「no deer, no rabbit and no second wolf」 | 捕猎改为「追踪足迹 + 潜伏蓄势」，**不含任何猎物入画**；结尾改为**它自己转身走回狼穴、独自蜷起歇息**（S16–S20） |
| 3 | **事实不符（已处理）** | 旧稿 S01 一镜里既讲「月光森林」又讲「一双发亮的眼睛在黑暗中出现」，**一镜两件事**，且与 S02 的出场重复 | 开场收敛为**一镜一事件**：S01 大远景出场 → S02 站定抬头 → S03 强壮凶猛，**眼睛**独立成 S05 极微距 | 节拍更干净；**代价**：+1 镜 |
| 4 | 事实不符（已处理） | 旧稿把海报长句 `Their eyes are sharp and they have a good sense of smell and hearing.` 压进 S04 一镜（字幕两件事、画面只有眼睛），`They can run fast and are very smart …` 也压进 S10 一镜 | 按 **page030 / page031 既有口径**拆句：**S05+S06**（眼睛 / 嗅觉听觉）、**S08+S09**（跑得快 / 捕猎时很聪明），字幕**按句分段、用词逐字不改**（仅加分句标点） | 海报 9 句**全覆盖**，见 §四 |
| 5 | 剧本逻辑（已处理） | 旧稿「听到树后声音 → 小狼跑出 → 头狼低头碰小狼」的母子/亲子线**凭空出现**，且前面没有任何铺垫 | 删除整条小狼线，结尾改为**收束式**：S15 抖雪 → S16 **原地转身**（唯一反向）→ S17–S19 走回狼穴、穴口卧下、蜷起歇息 → S20 拉远 | 首尾呼应（S01 的巢穴 = S20 的巢穴）；**代价**：失去「狼崽探头」的萌点，改用「独自归巢歇息」的安静收束 |
| 6 | 可执行性（已处理） | 旧稿 18 镜、单镜 3–4s（S13–S15 为 **4.0s，超过 3.4s 上限**），且**没有逐镜时间码** | v2 **20 镜 / 57.0s**，单镜 **2.4–3.2s**，逐镜时间码与衔接见 §三 | 动作镜给足（S03 凶猛 3.2s / S08 奔跑 3.0s / S09 潜行 3.2s / S12 嗥叫 3.2s），静态知识点镜压到 2.4–2.8s |
| 7 | 视觉流（已处理） | 旧稿**没有定义屏幕方向**，「狼群从两侧包抄」「走上高坡」多次无交代反向，观众会迷失 | 锁定轴线（**月亮 / 雪山脊线 / 松林恒在画面左，雪脊与倒木狼穴恒在画面右**），**S16 是全片唯一一次反向**并用「原地转身」明确交代，已在 `screen_direction` 里点名 | 见 §二 |
| 8 | 待知悉 | 海报上那张**雪地行走的真实灰狼照片**、雪花/星形图标（灰 · 黑 · 棕）、耳朵图标、岩石上的狼剪影（alpha）、奔跑狼剪影、生肉图标、仰头嗥叫的狼照片、页眉「36 关于狼可以教的英语」 | 照片与图标都是**排版素材**，全片只画一只 Lobo；`gray, black, or brown` 三色由 **S04 皮毛微距**里同一撮毛的**灰底 + 深灰鞍部 + 棕色杂毛**承担；页眉是标题、**不落字幕** | 全片**不出现任何文字、招牌**（硬约束：无文字） |
| 9 | 待知悉 | **S10 是全片唯一的空镜（`"guard": false`）**：模型在「无角色」的宽景里容易自己塞进一只狼（`pitfalls.md` #21） | 空镜不用宽景，改用**微距俯拍**（雪面足迹 + 巢穴口，无任何动物入画），`scene` 里显式写 `No animal of any kind is in the frame`；G3 体检（C6）**列为必查项**；若仍冒出狼 → `gen_storyboard.py --only shot10 --force`，必要时把 S10 改成「S11 的狼 + 足迹同框」的保守构图 | 见 §七 待办 |
| 10 | 待知悉 | 主角名与开场句 | 采用 **Lobo**（本批新增命名，可改）；海报 `raw_text` 无「Today, let's talk about…」句，S01 沿用 page002 / page030 / page031 的既有开场句作为**补充句 1**（全片仅此 1 句补充） | 补充句不计入海报覆盖率 |

**本版无遗留阻断项**：矛盾 1 / 2 / 5 已按「单角色 + 海报原句 100% 覆盖 + 一句一镜」处理完毕，无「待你选」的选项。

---

## 二、屏幕方向锁定（全片不可翻转）

```
【雪原全景】  雪原深处（月亮 · 雪山脊线 · 松林）← 左 ····· 画面 ····· 右 → 雪脊 + 倒木狼穴（Lobo 出发地）
【回程段】    月亮与松林方向 ← 左 ····· 画面 ····· 右 → 倒木狼穴（回程目标）
```

- **S01–S15**：Lobo 统一朝**左**（出场 → 站定抬头 → 强壮凶猛 → 厚皮毛 → 锐利的眼睛 → 嗅闻倾听 → 头狼站岩 → 快速奔跑 → 潜行追踪 → 群体足迹 → 合作捕猎 → 仰头嗥叫 → 倾听 → 雪中行走 → 抖雪）
- **S16：全片唯一一次反向** —— 用「**原地转身**」明确交代（雪地上的足迹拐出一个半圆），之后朝**右**走回狼穴
- **S17–S20**：承接 S16 的朝右方向（走回狼穴 → 穴口卧下 → 蜷起歇息 → 拉远收束），不再反向
- **道具位置写死**：月亮 / 雪山脊线 / 松林恒在**左**；倒木与狼穴口恒在**右**，跨镜不漂移
- **局部镜**（S04 皮毛 / S05 眼睛）：`scene` 里写死「其余部位出画、no eyes / no muzzle / no legs / no tail」

> 例外镜点名：**仅 S16**（转身朝右）；S17–S20 是 S16 转向后的自然延续，不另计例外。
> **全片仅 1 个空镜**（S10 足迹微距，`"guard": false`），其余 19 镜全部有角色入画。

---

## 三、分镜表（20 镜 / 57.0s）

> 每镜均含 **主体 / 动作（起→中→止）/ 镜头 / 衔接** 四要素。单镜连续动作 ≤ 3 个，一镜只讲一件事。

### 第一幕 · 雪原月夜：出场（3 镜 · 9.4s）

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接（上一镜末帧 → 本镜首帧） | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S01 | 0:00.0–0:03.2 | 3.2 | Lobo 出场（雪原 · 月亮 · 倒木） | 雪晶在光里飘过 → 尾巴轻摆、身体站定 → 雪原归于静 | 大远景，平视，缓慢推近 | —（开场） | **Today, let's talk about the wolf.**（补充句 1）<br>今天，让我们聊一聊狼。 |
| S02 | 0:03.2–0:06.2 | 3.0 | Lobo 全身（站上雪脊） | 四爪站定 → 抬头朝左转 → 两只尖耳抖一下定住 | 中景，平视 | S01 尾「雪原归于静」 → 本镜首「四爪刚落定、头刚开始抬起」 | **Wolves are amazing animals.**<br>狼是令人惊叹的动物。 |
| S03 | 0:06.2–0:09.4 | 3.2 | Lobo 头肩（凶猛姿态） | 头下压前伸、嘴唇掀起 → 颈肩毛竖起、前爪撑宽 → 保持凶猛姿态 | 中近景，平视 | S02 尾「耳朵抖一下、姿态定住」 → 本镜首「头刚开始下压、嘴唇刚掀起」 | **They look strong and fierce.**<br>它们看起来强壮且凶猛。 |

### 第二幕 · 认识这只狼：皮毛与感官（3 镜 · 8.0s）

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S04 | 0:09.4–0:12.2 | 2.8 | 颈肩厚皮毛（**仅毛入画**） | 毛在夜风里掀起一次 → 几根浮毛飘走 → 毛摊平不动 | 微距侧光（灰底 + 深灰鞍部 + 棕色杂毛） | S03 尾「凶猛姿态定住」 → 本镜首「颈肩毛刚竖起」 | **Wolves have thick fur that can be gray, black, or brown.**<br>狼有厚厚的皮毛，可能是灰色、黑色或棕色的。 |
| S05 | 0:12.2–0:14.6 | 2.4 | 两只眼睛（**仅眼睛入画**） | 瞳孔收成尖点 → 双眼慢慢转向左 → 眨一次眼、凝视定住 | 极微距（其余部位全部出画） | S04 尾「毛摊平」 → 本镜首「瞳孔刚开始收缩」 | **Their eyes are sharp,**<br>它们的眼睛很敏锐， |
| S06 | 0:14.6–0:17.4 | 2.8 | 侧脸口鼻 + 竖耳 | 口鼻压进雪里嗅两下 → 抬头、两只耳朵先后转向前 → 头端平定住 | 中近景侧脸 | S05 尾「眨一次眼、凝视定住」 → 本镜首「口鼻刚往雪里压」 | **and they have a good sense of smell and hearing.**<br>并且嗅觉和听觉都很好。 |

### 第三幕 · 狼的本事（6 镜 · 17.6s）

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S07 | 0:17.4–0:20.4 | 3.0 | Lobo 站上岩顶（领头姿态） | 前爪踏上岩顶边缘 → 下巴抬到最高、望向谷地 → 保持挺立姿态 | 低机位仰拍 | S06 尾「头端平定住」 → 本镜首「前爪刚踏上岩顶边缘」 | **There is a leader in the pack called the alpha wolf.**<br>狼群中有一个领导者，被称为头狼。 |
| S08 | 0:20.4–0:23.4 | 3.0 | Lobo 全身（全速奔跑） | 后腿蹬地 → 身体拉长、尾巴平伸 → 压低跑出画面下缘 | 全身侧面，跟移 | S07 尾「昂首挺胸定住」 → 本镜首「后腿刚蹬直、身体已离地」 | **They can run fast,**<br>它们跑得很快， |
| S09 | 0:23.4–0:26.6 | 3.2 | Lobo 潜行追踪（读足迹） | 口鼻贴近足迹、嗅闻 → 抬起一只前爪轻轻落下 → 压低冻结、视线锁死前方 | 中景，平视 | S08 尾「跑出画面下缘」 → 本镜首「四爪已落回雪地、口鼻刚贴近足迹」 | **and are very smart when catching their prey, like deer or rabbits.**<br>在捕捉像鹿或兔子这样的猎物时非常聪明。 |
| S10 | 0:26.6–0:29.4 | 2.8 | **空镜**：雪面足迹 + 巢穴口（**画面内没有任何动物**） | 雪晶落在足迹上 → 一小块雪屑滚进爪印 → 足迹静止不动 | 微距俯视（`"guard": false`） | S09 尾「压低凝视定住」 → 本镜首「画面切到雪面足迹（空镜）」 | **Wolves usually live in groups called packs.**<br>狼通常群居，被称为狼群。 |
| S11 | 0:29.4–0:32.2 | 2.8 | Lobo 合作捕猎的预备姿态 | 压低身形向左挪一步 → 三条足迹在它前方汇拢、身体沉得更低 → 保持潜行蹲姿 | 中景，平视 | S10 尾「足迹静止」 → 本镜首「已换成潜行低姿、一只前爪刚抬起」 | **They work together to hunt for food.**<br>它们一起合作捕猎食物。 |
| S12 | 0:32.2–0:35.4 | 3.2 | Lobo 仰头长嗥 | 下巴抬向月亮、张嘴 → 喉咙起伏、发出长长一声 → 头略低下定住 | 中景低机位 | S11 尾「保持潜行蹲姿定住」 → 本镜首「已站上岩顶、下巴刚开始上抬」 | **Wolves howl to communicate with each other.**<br>狼通过嗥叫来相互交流。 |

### 第四幕 · 回巢 · 收束（8 镜 · 22.0s）

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S13 | 0:35.4–0:37.8 | 2.4 | Lobo 头肩（嗥叫后倾听） | 口鼻落下、身体冻结 → 两只耳朵先后转向前听 → 完全静止 | 中近景，平视 | S12 尾「一声长嗥收尾」 → 本镜首「口鼻刚开始下落、耳朵刚转向前」 | *（无字幕 · 夜风与远处松枝声）* |
| S14 | 0:37.8–0:40.2 | 2.4 | Lobo 全身（雪中行走） | 抬起前腿踩进深雪 → 三步重步、尾巴拖出一道浅沟 → 中途停住 | 全身侧面 | S13 尾「耳朵转向前、定住」 → 本镜首「前腿刚抬离雪面」 | *（无字幕 · 踩雪的咯吱声）* |
| S15 | 0:40.2–0:42.8 | 2.6 | Lobo 抖落积雪 | 脊背弓起、毛炸开 → 从头到尾甩两下、雪晶飞散 → 毛落定站住 | 中景，平视 | S14 尾「停步定住」 → 本镜首「脊背刚弓起、毛刚开始甩开」 | *（无字幕 · 抖毛的扑簌声）* |
| S16 | 0:42.8–0:45.8 | 3.0 | Lobo 全身（**唯一反向**） | **原地转身**（头从左摆到右）→ 朝右走两步 → 倒木在画面里渐渐变大 | 全身侧面，机位固定 | S15 尾「毛与雪落定」 → 本镜首「身体已转到一半、尾巴指向左」 | *（无字幕 · 转身踩雪的落地声）* |
| S17 | 0:45.8–0:48.6 | 2.8 | Lobo 全身（走回狼穴） | 朝右走四步 → 越走越慢、靠近穴口 → 在穴口前停住 | 全身侧面跟移 | S16 尾「已朝右、前爪刚落地」 → 本镜首「身体已朝右、迈出第一步」 | *（无字幕 · 深雪里的脚步声）* |
| S18 | 0:48.6–0:51.4 | 2.8 | Lobo 穴口卧下 | 前腿折下 → 身体沉到肚皮贴雪 → 回头看一眼穴口、下巴放下 | 中景，平视 | S17 尾「在穴口前停住」 → 本镜首「前腿刚开始折下」 | *（无字幕 · 落雪与呼吸声）* |
| S19 | 0:51.4–0:54.2 | 2.8 | Lobo 蜷起歇息 | 呼吸放缓、一只耳朵轻颤 → 软软眨一次眼 → 眼睛半闭定住 | 中近景，平视 | S18 尾「下巴放下定住」 → 本镜首「呼吸刚开始放缓」 | *（无字幕 · 平缓的呼吸）* |
| S20 | 0:54.2–0:57.0 | 2.8 | Lobo + 倒木 + 整片雪林 | 在穴口静止、胸口轻微起伏 → 镜头缓慢拉远拉高 → 露出整片月光雪林 | 大远景拉远（收尾） | S19 尾「眼睛半闭定住」 → 本镜首「身体已完全静下来」 | *（无字幕 · 夜风与远处松涛）* |

**合计：57.0 秒 / 20 镜**（单镜 2.4–3.2s，均值 2.85s）

---

## 四、知识点覆盖核对（海报全部台词）

| 海报台词（`raw_text`，逐字） | 落点 |
|:---|:---:|
| Wolves are amazing animals. | **S02** ✅ |
| They look strong and fierce. | **S03** ✅ |
| Wolves have thick fur that can be gray, black, or brown. | **S04** ✅ |
| Their eyes are sharp and they have a good sense of smell and hearing. | **S05–S06** ✅（拆 2 镜） |
| There is a leader in the pack called the alpha wolf. | **S07** ✅ |
| They can run fast and are very smart when catching their prey, like deer or rabbits. | **S08–S09** ✅（拆 2 镜） |
| Wolves usually live in groups called packs. | **S10** ✅ |
| They work together to hunt for food. | **S11** ✅ |
| Wolves howl to communicate with each other. | **S12** ✅ |
| *（补充句 1）* Today, let's talk about the wolf. | S01 |

**9/9 海报句子全覆盖（100%），共 12 条字幕**（S01 为补充句，句式与 page002 / page030 / page031 的既有开场句同构，全片仅此 1 句补充）；
**无字幕镜 8 个**（S13–S20）；**空镜 1 个**（S10，`"guard": false`）。

> 注 1：海报 `raw_text` 的 8 个句块里，**第 1 块含 2 句**（`Wolves are amazing animals. They look strong and fierce.`），故英文句共 **9 句**；本版按「一句一镜」拆到 S02 / S03。
> 注 2：两句复合句按 **page030 / page031 既有口径**拆成 2 镜，**字幕按句分段、用词逐字不改**，仅加分句标点（`Their eyes are sharp,` / `They can run fast,`），不新增任何词汇。
> 注 3：海报里**没有**「狼吃草」「狼有爪子」之类的句子，本版也**不新增任何海报外台词**（旧稿的 `The wolf says …` 一类编造句全部删除）。

---

## 五、情绪曲线

```
神秘(雪原月夜) → 憨厚(站上雪脊抬头) → 威武(强壮凶猛)
  → 厚实(颈肩厚皮毛) → 锐利(瞳孔收成尖点) → 灵敏(嗅雪竖耳)
  → 威严(站上岩顶领头) → 迅猛(全速奔跑) → 机敏(读足迹潜行)
  → 群居(雪面足迹与巢穴) → 默契(合作捕猎预备姿态) → 苍凉(仰头长嗥)
  → 警觉(嗥叫后倾听) → 沉稳(雪中行走) → 轻快(抖落积雪)
  → 归巢(原地转身) → 安心(走回狼穴) → 松弛(穴口卧下)
  → 治愈(蜷起歇息、镜头拉远)
```

---

## 六、生成参数

| 项 | 值 |
|:---|:---|
| 风格 | **C · 2D+3D 混合**（动漫造型 + 描边 + 3D 打光材质） |
| 光影块 | `Cold blue moonlight over fresh snow, soft volumetric moonbeams through the pine trunks, gentle rim light on the fur.` |
| 角色基准图 | `character/ref.png`（**单角色参考图**：一只 Lobo、全身、平背景；不用三视图直接作参考） |
| 生图模型 | 内网 `qwen-image-2.1`，16:9，standard 档 |
| 生视频模型 | 内网 `h3-ref2v`，**单首帧 + 运动描述**（不用双图锚定，见 `pitfalls.md` #5） |
| 片段规格 | 1344×768 / 24fps，每镜按上表时长（请求取整秒，后期裁到目标时长） |
| 成片规格 | 1344×768 / 24fps / 57.0s / H.264 |
| 字幕 | 白粗体 + 黑描边，英文在上、中文在下 |
| 配音 | 童声（复用 page001 / page002 方案：F5-TTS 克隆，流程见 `references/tts-voice.md`；音色需你确认） |
| 配乐 | 木琴风格轻快 BGM（numpy 合成），结尾 6s 渐弱 |

### 风格块（全片逐字复用）

```
Stylised 2.5D cartoon animation. Character designed like 2D anime: clean uniform outlines,
exaggerated cute chibi proportions, big expressive eyes - rendered with 3D lighting and materials:
glossy specular highlights, soft 3D shadows, high saturation, bright punchy colours.
Looks like 2D anime but lit like 3D. Family-friendly children's animation, cinematic 16:9 frame,
no text, no subtitles, no watermark. Cold blue moonlight over fresh snow, soft volumetric moonbeams
through the pine trunks, gentle rim light on the fur.
```

### 角色块（全片逐字复用）

```
Lobo, a young grey wolf cub: soft thick silver-grey fur with a darker charcoal saddle across his back
and shoulders, a pale cream chest, muzzle and lower legs, two large pointed ears with dark rims and
pale inner fur, two big amber-yellow eyes with black pupils and bright highlights, one black nose at
the tip of a long pale muzzle, four sturdy legs with pale cream paws, and one thick bushy grey tail
with a dark tip. No collar, no accessories.
```

### 唯一性护栏（由脚本自动追加，逐字复用）

```
EXACTLY ONE character in the entire frame. No second copy of the character, no other animals,
no humans.
```

### 场景块要点（写死方向与道具位置，防跨镜漂移）

```
雪原全景：月亮 / 雪山脊线 / 松林恒在画面 LEFT；倒木与狼穴口恒在画面 RIGHT。
回程段：月亮与松林恒在画面 LEFT；倒木狼穴恒在画面 RIGHT。
局部镜（S04 皮毛 / S05 眼睛）：scene 里写死「其余部位出画、no eyes / no muzzle / no legs / no tail」。
S09 / S11 的足迹：雪面上的爪印只是道具，画面里**只有一条狼**，scene 里写明「no deer, no rabbit,
                    no second wolf」。
S10 为**全片唯一空镜**（`"guard": false`）：微距俯拍雪面足迹与巢穴口，scene 里写明
                    「No animal of any kind is in the frame」；G3 体检（C6）列为必查项。
```

### 分组与检查点（`references/staged-generation.md`）

| 组 | 命令 | 出口判据 |
|:--:|:---|:---|
| G2 | `python3 skills/kids-english-video/scripts/gen_character.py --brief pages/page038/brief.json --out pages/page038/character` | `turnaround.png` / `expressions.png` / `ref.png` 三张齐（三视图里**必须只有一只小灰狼**，否则先修参考图） |
| G3 | `python3 skills/kids-english-video/scripts/gen_storyboard.py --brief pages/page038/brief.json --out pages/page038/storyboard --jobs 3` + `make_sheet.py` | 20 张 `shotNN.png` + `sheet.png`；**G3 后必停人工复核（C6）**，重点查 **S10 空镜里有没有凭空冒出一只狼**、S04/S05 是否被画成全身、屏幕方向是否左右颠倒 |
| G4 | `gen_clips.py`（**建议独立会话**，2–3 路并行） | 20 段 `clips/shotNN.mp4` |
| G5 | 字幕 / 配音 / 配乐 / 合成 | `final/movie.mp4` |

---

## 七、待办

- [x] 剧本 v2（本文件，20 镜 / 57.0s）
- [x] `brief.json`（机器交接契约，20 镜、时长精确 57.0）
- [ ] 角色定妆（G2）：Lobo 三视图 + 九宫格表情 + 单角色参考图 → 用户确认（检查点 C4 / C5）
- [ ] 分镜图（G3）：20 张首帧 + 分镜板 → **G3 后必停复核（C6）**，**S10 空镜列为必查项**
- [ ] 视频片段（G4，另一个会话执行）
- [ ] 字幕 / 配音 / 配乐 / 合成（G5）