# 《小斑马 Ziggy》分镜脚本 · v2（连贯性修订版）

> 依 `skills/kids-english-video`（**G1：剧本审查 + 连贯性检测**）重写，替换 `pages/page039/script.md`（旧 18 镜草稿，保留不删）
> 原型：`pages/page039/page039.png`「37 关于斑马可以教的英语」（8 句英文）
> 主角：**小斑马 Ziggy**（单独出场）｜风格：**C · 2D+3D 混合**｜生视频：内网 `h3-ref2v`
> 总时长：**57.0 秒 / 20 镜**（每镜 2.4–3.2s，均值 2.85s）｜上限 60s

---

## 一、相对 v1 的改动（审查与矛盾清单）

| # | 类型 | 问题 | 采纳方案 | 处理 / 代价 |
|:--:|:--:|:---|:---|:---|
| 1 | **阻断（已处理）** | 旧稿 S06「画面拉开，**一大群斑马**在草原上吃草走动」、S10「周围的斑马迅速聚拢到一起」、S17「一只**小斑马**出场」、S18「斑马一家」——**需要一整群斑马 + 一只小斑马**，直接违反「全片只有一个角色、无第二只动物」 | 按**单角色口径**：主角只保留**一只**小斑马 Ziggy。`herds` 句落在**水洼边尘土里无数串蹄印**（S09 空镜），`stay together to protect…` 句落在**它自己站在被踩踏成圈的草地上、竖耳警觉**（S10），条纹/尾巴/耳朵等句全部落在**它自己身上** | 字幕逐字不动、画面只有一只斑马；**代价**：字幕讲「群居 / 待在一起」，画面是同一条斑马与蹄印，**字幕—画面不完全对齐**（同 page031「雌孔雀句落在同一只雄孔雀身上」口径） |
| 2 | **阻断（已处理）** | 旧稿 S09「**发现狮子**」、S10「面朝狮子」——**引入一只狮子**，既是第二只动物，也不适合儿童片直接呈现捕食者 | 狮子**删除**；`dangerous animals like lions` 句落在**Ziggy 竖耳警觉、站在被踩踏成圈的草地上望向远方**（S10），`scene` 里显式写明「no lion, no other zebra and no other animal appears anywhere」 | 危险由**它的警觉姿态 + 环形踩踏痕迹**承担，**不出现任何捕食者** |
| 3 | **事实不符（已处理）** | 旧稿 S02 一镜里既讲「原地转一圈展示全身条纹」又讲整句条纹句，**一镜两件事**；S03 又单独讲 `cool and different` 句，与 S02 重复展示条纹 | 拆成**一镜一事件**：S02 条纹微距 → S03 全身条纹 → S04 独自站定的酷姿态 | 节拍更干净；**代价**：+1 镜 |
| 4 | 事实不符（已处理） | 旧稿把海报长句 `Zebras are quite tall and have long legs, which help them run fast.` 压进 S04 一镜，`They have a tail and big ears too.` 压进 S05 一镜（尾巴 + 耳朵一镜两件事） | 按 **page030 / page031 既有口径**拆句：**S05+S06**（高个子 / 长腿奔跑）、**S07+S08**（尾巴 / 大耳朵），字幕**按句分段、用词逐字不改**（仅加分句标点） | 海报 8 句**全覆盖**，见 §四 |
| 5 | 剧本逻辑（已处理） | 旧稿「奔跑 → 奔跑高潮 → 安全停歇」三段连续奔跑**动机模糊**（被谁追？），且「安全停歇」夹在捕猎危险之后；结尾又冒出小斑马，与「安全」主题脱节 | 删除无动机的奔跑高潮与「被追」暗示；`run fast` 只保留**一次全速奔跑**（S06）；结尾改为**收束式**：S13 醒来 → S14 甩身 → S15 抬头远望 → S16 小跑 → S17 **原地转身**（唯一反向）→ S18–S20 走进金合欢树荫、树荫下站定、夕阳拉远 | 首尾呼应（S01 的金合欢树 = S20 的金合欢树）；**代价**：失去「小斑马出场」的萌点，改用「独自走进树荫歇息」的安静收束 |
| 6 | 可执行性（已处理） | 旧稿 18 镜、单镜 3–4s（S13–S15 为 **4.0s，超过 3.4s 上限**），且**没有逐镜时间码** | v2 **20 镜 / 57.0s**，单镜 **2.4–3.2s**，逐镜时间码与衔接见 §三 | 动作镜给足（S06 奔跑 3.2s / S12 站着睡觉 3.2s / S17 转身 3.0s），静态知识点镜压到 2.4–2.8s |
| 7 | 视觉流（已处理） | 旧稿**没有定义屏幕方向**，「原地转一圈」「奔跑」「安全停歇」多次无交代反向，观众会迷失 | 锁定轴线（**金合欢树 / 水洼 / 远山恒在画面左，草坡与白蚁丘恒在画面右**），**S17 是全片唯一一次反向**并用「原地转身」明确交代，已在 `screen_direction` 里点名 | 见 §二 |
| 8 | 待知悉 | 海报上那张**全身侧面斑马照片**、小斑马卡通图标、斑马群照片、草丛图标、**狮子照片**、`Zzz…` 睡觉图标、页眉「37 关于斑马可以教的英语」 | 照片与图标都是**排版素材**，全片只画一只 Ziggy；**狮子照片不落画面**，只由 S10 的警觉姿态承担；`Zzz…` 由 **S12 的站立睡姿**承担；页眉是标题、**不落字幕** | 全片**不出现任何文字、招牌**（硬约束：无文字） |
| 9 | 待知悉 | **S09 是全片唯一的空镜（`"guard": false`）**：模型在「无角色」的宽景里容易自己塞进一群斑马（`pitfalls.md` #21） | 空镜不用宽景，改用**微距俯拍**（水洼边的尘土与蹄印，无任何动物入画），`scene` 里显式写 `No animal of any kind is in the frame`；G3 体检（C6）**列为必查项**；若仍冒出斑马 → `gen_storyboard.py --only shot09 --force`，必要时把 S09 改成「S10 的斑马 + 蹄印同框」的保守构图 | 见 §七 待办 |
| 10 | 待知悉 | 主角名与开场句 | 采用 **Ziggy**（本批新增命名，可改）；海报 `raw_text` 无「Today, let's talk about…」句，S01 沿用 page002 / page030 / page031 的既有开场句作为**补充句 1**（全片仅此 1 句补充） | 补充句不计入海报覆盖率 |

**本版无遗留阻断项**：矛盾 1 / 2 / 5 已按「单角色 + 海报原句 100% 覆盖 + 一句一镜」处理完毕，无「待你选」的选项。

---

## 二、屏幕方向锁定（全片不可翻转）

```
【草原全景】  草原深处（金合欢树 · 水洼 · 远山）← 左 ····· 画面 ····· 右 → 草坡 + 白蚁丘（Ziggy 出发地）
【回程段】    水洼与金合欢树方向 ← 左 ····· 画面 ····· 右 → 金合欢树荫（回程目标）
```

- **S01–S16**：Ziggy 统一朝**左**（出场 → 条纹 → 全身条纹 → 酷姿态 → 高个子 → 长腿奔跑 → 尾巴 → 大耳朵 → 群体足迹 → 警觉守护 → 低头吃草 → 站着睡觉 → 醒来 → 甩身 → 抬头远望 → 小跑）
- **S17：全片唯一一次反向** —— 用「**原地转身**」明确交代（尘土里的蹄印拐出一个半圆），之后朝**右**走向金合欢树荫
- **S18–S20**：承接 S17 的朝右方向（走进树荫 → 树荫下站定 → 夕阳拉远），不再反向
- **道具位置写死**：金合欢树 / 水洼 / 远山恒在**左**；草坡与白蚁丘恒在**右**，跨镜不漂移
- **局部镜**（S02 条纹 / S07 尾巴 / S08 大耳朵）：`scene` 里写死「其余部位出画、no head / no eyes / no ears / no legs / no tail」

> 例外镜点名：**仅 S17**（转身朝右）；S18–S20 是 S17 转向后的自然延续，不另计例外。
> **全片仅 1 个空镜**（S09 蹄印微距，`"guard": false`），其余 19 镜全部有角色入画。

---

## 三、分镜表（20 镜 / 57.0s）

> 每镜均含 **主体 / 动作（起→中→止）/ 镜头 / 衔接** 四要素。单镜连续动作 ≤ 3 个，一镜只讲一件事。

### 第一幕 · 草原日出：出场（2 镜 · 6.0s）

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接（上一镜末帧 → 本镜首帧） | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S01 | 0:00.0–0:03.2 | 3.2 | Ziggy 出场（草原 · 金合欢树 · 水洼） | 干草轻摆 → 尘埃在光里飘过、尾巴轻甩 → 草原归于静 | 大远景，平视，缓慢推近 | —（开场） | **Today, let's talk about the zebra.**（补充句 1）<br>今天，让我们聊一聊斑马。 |
| S02 | 0:03.2–0:06.0 | 2.8 | 肩侧条纹（**仅条纹入画**） | 短毛在晨风里掀起一次 → 几根浮毛飘走 → 条纹摊平不动 | 微距侧光 | S01 尾「草原归于静」 → 本镜首「肩侧条纹已入画」 | **Zebras have black and white stripes,**<br>斑马全身都有黑白相间的条纹， |

### 第二幕 · 认识斑马：条纹与身形（6 镜 · 17.4s）

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S03 | 0:06.0–0:09.0 | 3.0 | Ziggy 全身（全身条纹） | 身体转正让条纹横贯画面 → 甩一下尾巴 → 四蹄站方定住 | 全身侧面 | S02 尾「条纹摊平」 → 本镜首「身体刚转正、全身入画」 | **all over their bodies.**<br>斑马全身都有黑白相间的条纹。 |
| S04 | 0:09.0–0:12.0 | 3.0 | Ziggy 独自站定的酷姿态 | 头抬到最高、转向镜头 → 四蹄踩方、尾巴翘起 → 保持挺立姿态 | 中景，平视 | S03 尾「四蹄站方定住」 → 本镜首「头刚开始抬高」 | **These stripes make them look really cool and different from other animals.**<br>这些条纹使它们看起来非常酷，与其他动物不同。 |
| S05 | 0:12.0–0:15.0 | 3.0 | Ziggy 全身（高高的个子） | 四条长腿蹬直 → 头抬到最高、身体拉到最长 → 保持高姿不动 | 全身侧面 | S04 尾「抬头挺胸定住」 → 本镜首「四条长腿刚开始蹬直」 | **Zebras are quite tall,**<br>斑马相当高， |
| S06 | 0:15.0–0:18.2 | 3.2 | Ziggy 全身（全速奔跑） | 后腿蹬地、四蹄离地 → 长腿前后伸开、尾巴平伸 → 跑出画面下缘 | 全身侧面，跟移 | S05 尾「站到最高定住」 → 本镜首「后腿刚蹬地、四蹄离地」 | **and have long legs, which help them run fast.**<br>有长腿，这有助于它们跑得很快。 |
| S07 | 0:18.2–0:20.6 | 2.4 | 臀部与尾巴（**局部**） | 尾巴向右甩出 → 甩回、黑尖再弹一下 → 尾巴垂下不动 | 中近景 | S06 尾「跑出画面下缘」 → 本镜首「四蹄已落回草地、臀部与尾巴入画」 | **They have a tail**<br>它们也有一条尾巴， |
| S08 | 0:20.6–0:23.4 | 2.8 | 头与大耳朵（**局部**） | 两只大耳朵先后转向前 → 一起向后弹一下 → 竖定不动 | 中近景正面 | S07 尾「尾巴垂定」 → 本镜首「头刚转向镜头、耳朵刚开始转动」 | **and big ears too.**<br>和大耳朵。 |

### 第三幕 · 斑马的习性（4 镜 · 11.4s）

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S09 | 0:23.4–0:25.8 | 2.4 | **空镜**：水洼边的尘土与蹄印（**画面内没有任何动物**） | 尘土飘过蹄印、落进凹痕 → 一根干草茎在风里摇一下 → 蹄印静止不动 | 微距俯视（`"guard": false`） | S08 尾「耳朵竖定」 → 本镜首「画面切到水洼边的蹄印（空镜）」 | **Zebras live in groups called herds.**<br>斑马群居，被称为马群。 |
| S10 | 0:25.8–0:28.6 | 2.8 | Ziggy 警觉守护 | 头猛地抬起、两只耳朵同时前竖 → 站在踩踏成圈的草地上静止一瞬 → 呼一口气、保持警觉 | 中景，平视 | S09 尾「蹄印静止」 → 本镜首「已换成抬头警觉的站姿」 | **They stay together to protect themselves from dangerous animals like lions.**<br>它们待在一起以保护自己免受像狮子这样的危险动物的伤害。 |
| S11 | 0:28.6–0:31.6 | 3.0 | Ziggy 低头吃草 | 脖子低下去、口鼻埋进草丛 → 啃两口、抬一点头咀嚼 → 再低头咬一口 | 中景，平视 | S10 尾「警觉姿态定住」 → 本镜首「脖子刚开始低下」 | **Zebras are grass-eating animals.**<br>斑马是食草动物。 |
| S12 | 0:31.6–0:34.8 | 3.2 | Ziggy 站着睡觉 | 眼睛闭上、脖子松下来 → 身体极轻微晃一下、一只耳朵轻颤 → 保持站姿睡着 | 全身侧面 | S11 尾「咀嚼停住」 → 本镜首「眼睛刚闭上、四条腿已锁直」 | **One interesting thing about zebras is that they sleep standing up.**<br>关于斑马的一件有趣的事情是它们站着睡觉。 |

### 第四幕 · 走进树荫 · 收束（8 镜 · 22.2s）

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S13 | 0:34.8–0:37.2 | 2.4 | Ziggy 头（醒来） | 两只眼睛睁开 → 两只大耳朵先后上抬前竖 → 抬头、眨一次眼 | 中近景，平视 | S12 尾「站着睡着定住」 → 本镜首「眼睛刚睁开一条缝」 | *（无字幕 · 清晨的鸟鸣）* |
| S14 | 0:37.2–0:39.8 | 2.6 | Ziggy 甩身抖尘 | 身体扭起、鬃毛炸开 → 从头到尾甩两下、尘土飞散 → 鬃毛与尾巴落定 | 全身侧面 | S13 尾「睁眼竖耳」 → 本镜首「身体刚扭起、开始甩身」 | *（无字幕 · 甩身的扑簌声）* |
| S15 | 0:39.8–0:42.4 | 2.6 | Ziggy 抬头远望 | 头抬到最高 → 两只耳朵前竖、望向远处 → 慢慢呼气、保持姿态 | 中景，平视 | S14 尾「甩完站定」 → 本镜首「头刚开始抬起远望」 | *（无字幕 · 草原上的风声）* |
| S16 | 0:42.4–0:45.2 | 2.8 | Ziggy 全身（朝左小跑） | 抬起前蹄、小跑四步 → 靠近树荫、逐渐减速 → 四蹄站定 | 全身侧面跟移 | S15 尾「远望姿态定住」 → 本镜首「前蹄刚抬起、开始小跑」 | *（无字幕 · 轻快的蹄声）* |
| S17 | 0:45.2–0:48.2 | 3.0 | Ziggy 全身（**唯一反向**） | **原地转身**（头从左摆到右）→ 朝右走两步 → 金合欢树在画面里渐渐变大 | 全身侧面，机位固定 | S16 尾「在树荫边停住」 → 本镜首「身体已转到一半、尾巴指向左」 | *（无字幕 · 转身踩草的落地声）* |
| S18 | 0:48.2–0:51.2 | 3.0 | Ziggy 全身（走进树荫） | 朝右走四步 → 越走越慢、走进树荫 → 在树下站定 | 全身侧面跟移 | S17 尾「已朝右、前蹄刚落地」 → 本镜首「身体已朝右、迈出第一步」 | *（无字幕 · 树荫里的安静）* |
| S19 | 0:51.2–0:54.2 | 3.0 | Ziggy 树荫下站定 | 头低向草丛 → 长呼一口气、两只耳朵松到两侧 → 安静站住不动 | 中景，平视 | S18 尾「在树荫下停住」 → 本镜首「脖子刚开始低下」 | *（无字幕 · 平缓的呼吸）* |
| S20 | 0:54.2–0:57.0 | 2.8 | Ziggy + 金合欢树 + 整片草原 | 在树荫里静止、尾巴轻摆 → 镜头缓慢拉远拉高 → 露出整片金色草原 | 大远景拉远（收尾） | S19 尾「安静站定」 → 本镜首「身体已完全静下来」 | *（无字幕 · 晚风与远处草浪）* |

**合计：57.0 秒 / 20 镜**（单镜 2.4–3.2s，均值 2.85s）

---

## 四、知识点覆盖核对（海报全部台词）

| 海报台词（`raw_text`，逐字） | 落点 |
|:---|:---:|
| Zebras have black and white stripes all over their bodies. | **S02–S03** ✅（拆 2 镜） |
| These stripes make them look really cool and different from other animals. | **S04** ✅ |
| Zebras are quite tall and have long legs, which help them run fast. | **S05–S06** ✅（拆 2 镜） |
| They have a tail and big ears too. | **S07–S08** ✅（拆 2 镜） |
| Zebras live in groups called herds. | **S09** ✅ |
| They stay together to protect themselves from dangerous animals like lions. | **S10** ✅ |
| Zebras are grass-eating animals. | **S11** ✅ |
| One interesting thing about zebras is that they sleep standing up. | **S12** ✅ |
| *（补充句 1）* Today, let's talk about the zebra. | S01 |

**8/8 海报句子全覆盖（100%），共 12 条字幕**（S01 为补充句，句式与 page002 / page030 / page031 的既有开场句同构，全片仅此 1 句补充）；
**无字幕镜 8 个**（S13–S20）；**空镜 1 个**（S09，`"guard": false`）。

> 注 1：四句复合句按 **page030 / page031 既有口径**拆成 2 镜，**字幕按句分段、用词逐字不改**，仅加分句标点（`Zebras have black and white stripes,` / `They have a tail`），不新增任何词汇。
> 注 2：海报**没有**「斑马跑多快」「斑马有几颗牙」之类的句子，本版也**不新增任何海报外台词**（旧稿里为「被追」编造的过渡镜头全部删除）。
> 注 3：海报左上的**狮子照片**属排版素材，**不进画面**；`dangerous animals like lions` 由 S10 的竖耳警觉姿态承担（同 page031「雌孔雀 / 小孔雀句落在同一只雄孔雀身上」口径）。

---

## 五、情绪曲线

```
开阔(草原日出) → 醒目(条纹微距) → 独特(全身条纹)
  → 自信(独自站定的酷姿态) → 挺拔(高高的个子) → 自由(长腿全速奔跑)
  → 灵动(甩尾巴) → 可爱(大耳朵转动) → 群居(水洼边的蹄印)
  → 警觉(竖耳守护) → 满足(低头吃草) → 有趣(站着睡着)
  → 苏醒(睁眼竖耳) → 轻快(甩身抖尘) → 远望(望向草原深处)
  → 归家(原地转身) → 安心(走进金合欢树荫) → 松弛(树荫下站定)
  → 治愈(夕阳里安静下来、镜头拉远)
```

---

## 六、生成参数

| 项 | 值 |
|:---|:---|
| 风格 | **C · 2D+3D 混合**（动漫造型 + 描边 + 3D 打光材质） |
| 光影块 | `Warm golden savanna sunlight, soft dust haze in the air, gentle rim light on the short fur.` |
| 角色基准图 | `character/ref.png`（**单角色参考图**：一只 Ziggy、全身、平背景；不用三视图直接作参考） |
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
no text, no subtitles, no watermark. Warm golden savanna sunlight, soft dust haze in the air,
gentle rim light on the short fur.
```

### 角色块（全片逐字复用）

```
Ziggy, a young zebra: crisp narrow black and white stripes all over his body, neck and rump, a short
upright black-and-white mane along his neck, two big rounded ears with pale inner fur and black rims,
two large dark eyes with bright highlights, one soft grey muzzle with a small black nose, four long
slim legs with black hooves, a white belly, and one short tufted tail with a black tip. No collar,
no accessories.
```

### 唯一性护栏（由脚本自动追加，逐字复用）

```
EXACTLY ONE character in the entire frame. No second copy of the character, no other animals,
no humans.
```

### 场景块要点（写死方向与道具位置，防跨镜漂移）

```
草原全景：金合欢树 / 水洼 / 远山恒在画面 LEFT；草坡与白蚁丘恒在画面 RIGHT。
回程段：水洼与金合欢树恒在画面 LEFT；金合欢树荫恒在画面 RIGHT。
局部镜（S02 条纹 / S07 尾巴 / S08 大耳朵）：scene 里写死「其余部位出画、no head / no eyes /
                   no ears / no legs / no tail」。
S10 警觉镜：画面里**只有一条斑马**，scene 里写明「no lion, no other zebra, no other animal」；
             「群」由脚下被踩踏成圈的草地承担。
S09 为**全片唯一空镜**（`"guard": false`）：微距俯拍水洼边的尘土与蹄印，scene 里写明
             「No animal of any kind is in the frame」；G3 体检（C6）列为必查项。
```

### 分组与检查点（`references/staged-generation.md`）

| 组 | 命令 | 出口判据 |
|:--:|:---|:---|
| G2 | `python3 skills/kids-english-video/scripts/gen_character.py --brief pages/page039/brief.json --out pages/page039/character` | `turnaround.png` / `expressions.png` / `ref.png` 三张齐（三视图里**必须只有一只小斑马**，否则先修参考图） |
| G3 | `python3 skills/kids-english-video/scripts/gen_storyboard.py --brief pages/page039/brief.json --out pages/page039/storyboard --jobs 3` + `make_sheet.py` | 20 张 `shotNN.png` + `sheet.png`；**G3 后必停人工复核（C6）**，重点查 **S09 空镜里有没有凭空冒出一群斑马**、S10 有没有多出一只狮子、S02/S07/S08 是否被画成全身、屏幕方向是否左右颠倒 |
| G4 | `gen_clips.py`（**建议独立会话**，2–3 路并行） | 20 段 `clips/shotNN.mp4` |
| G5 | 字幕 / 配音 / 配乐 / 合成 | `final/movie.mp4` |

---

## 七、待办

- [x] 剧本 v2（本文件，20 镜 / 57.0s）
- [x] `brief.json`（机器交接契约，20 镜、时长精确 57.0）
- [ ] 角色定妆（G2）：Ziggy 三视图 + 九宫格表情 + 单角色参考图 → 用户确认（检查点 C4 / C5）
- [ ] 分镜图（G3）：20 张首帧 + 分镜板 → **G3 后必停复核（C6）**，**S09 空镜与 S10 有无狮子列为必查项**
- [ ] 视频片段（G4，另一个会话执行）
- [ ] 字幕 / 配音 / 配乐 / 合成（G5）