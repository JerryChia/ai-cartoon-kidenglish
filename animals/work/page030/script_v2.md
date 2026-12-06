# 《袋鼠妈妈 Kiki》分镜脚本 · v2（连贯性修订版）

> 依 `skills/kids-english-video`（阶段 1–2：剧本审查 + 连贯性检测）重写，替换 `pages/page030/script.md`（旧 18 镜草稿，保留不删）
> 原型：`pages/page030/page030.png`「30 关于袋鼠可以教的英语」（9 句英文 + 5 个身体部位标注）
> 主角：**袋鼠妈妈 Kiki**（单独出场）｜风格：**C · 2D+3D 混合**｜生视频：内网 `h3-ref2v`
> 总时长：**57.0 秒 / 20 镜**（每镜 2.4–3.2s，均值 2.85s）｜上限 60s

---

## 一、审查与矛盾清单（需你决策）

| # | 类型 | 问题 | 处理 / 待定 |
|:--:|:--:|:---|:---|
| 1 | **阻断（已处理）** | 旧 `script.md` 结尾是「**口袋里的小袋鼠探头 → 小袋鼠跳出来 → 大小袋鼠在一起**」，直接违反「全片只有一个角色」 | 按**决策基线 1 + 本批专门口径**：**袋鼠主角取带育儿袋的成年母袋鼠**，但**袋内绝不出现第二只袋鼠**。删掉「小袋鼠探头 / 跳出来 / 同框」三镜，结尾改为 **S16 转身 → S17 跳回桉树荫 → S18 蹲坐歇息 → S19 安静下来 → S20 夕阳拉远**。**代价**：失去「育儿袋里探出小脑袋」的萌点，改用「妈妈低头看自己的空育儿袋 + 独自歇息」的温情收束 |
| 2 | **决策基线 2（字幕不改）** | `Female kangaroos have pouches, which they carry their babies.` 讲「用育儿袋携带宝宝」，而画面里不能有第二只袋鼠 | **字幕逐字保留**（教学文本不动），画面**只有一只母袋鼠**：S14 里 Kiki 抬起一只前爪把育儿袋口轻轻拉开、低头往里看，袋内**只有柔软的奶白色绒毛衬里、空无一物**，随后袋口轻轻合回肚皮。`scene` 里显式写 `EXACTLY ONE kangaroo`，并写明袋内没有任何小动物。**代价**：观众看到的是「妈妈照看育儿袋」的动作，宝宝的画面完全省略 |
| 3 | **决策基线 2（字幕不改）** | 海报英文身体句 `The kangaroo has two long ears, one long snout, two front paws, two back legs and one strong tail.` **没有提到 pouch**，而海报中文写的是「…一个育儿袋和一条强壮的尾巴。」（中英不一致） | **中英字幕都逐字照抄海报，不互相补齐**：英文按部位分段后仍无 pouch，中文分段里保留「育儿袋」。为了让中文那句有画面对应，**S07（`and one strong tail.` / 「一个育儿袋和一条强壮的尾巴。」）用全身侧面同时拍到「粗壮的尾巴 + 肚皮上的育儿袋」**，两个物件同框。**代价**：S07 的英文只提尾巴、中文还提育儿袋，靠同框把两边都照顾到 |
| 4 | 事实不符（已处理） | 旧稿编造了 `The kangaroo has brown short fur.`、`The kangaroo says …`、`two big black eyes` 等海报没有的台词；海报真句 `Kangaroos fight with their front paws and kick with their back legs.` / `They use their tails to support their bodies and keep balance.` / `They like open grasslands and deserts.` / `They can jump 12 meters far.` 反而没有落点 | 编造句**删除**；四句海报真句各归位一镜：**S10 前爪搏斗后腿踢**、**S11 尾巴支撑与平衡**、**S13 开阔草原与沙漠**、**S09 远跳 12 米**。海报 `kangaroos eat grass and leaves.` 首字母小写属明显排版错误，按规范改为 `Kangaroos eat grass and leaves.` |
| 5 | 剧本逻辑（已处理） | 旧稿「发现草原 → 跳起来」动机模糊，且与「跳 12 米」重复；「展示口袋」挤在吃东西之后没有逻辑 | 跳跃段收敛为 **S09 一次远跳（12 米）**；育儿袋独立成 **S14**，放在「吃草（S08）→ 远跳（S09）→ 搏斗（S10）→ 尾巴支撑（S11）」之后，作为「认识这只母袋鼠」的收口 |
| 6 | 可执行性（已处理） | 旧稿 18 镜 × 3s = **54s**，与 57s 不符；身体部位长句（2 long ears / 1 long snout / 2 front paws / 2 back legs / 1 strong tail）挤在少数几镜里 | v2 **20 镜**，逐镜 2.4–3.2s，精确 **57.0s**；海报那句 5 部位长句按 **page002 既有口径**拆成 **S03–S07** 逐部位一镜（字幕按部位分段沿用原句，见 §四注） |
| 7 | 视觉流（已处理） | 旧稿**没有定义屏幕方向**，「跳向草原 / 跳回树荫」两次反向都没交代 | 锁定轴线（**内陆深处与红色巨石恒在左 / 桉树丛与水洼恒在右**），**S16 是全片唯一一次反向**并用「原地转身」明确交代，已在 `screen_direction` 里点名 |
| 8 | **已按 G3 实拍口径修订** | 原设计 S01 为「无角色空镜」（只有红土、巨石与桉树），但 G3 出图（已去掉参考图与角色块）仍稳定给出一只袋鼠；且 S01 承载开场补充句 `Today, let's talk about the kangaroo.`，袋鼠入画更贴合 | 改为 **S01 = 角色出场镜**：`"guard": false` 去掉，`scene` 按已出图逐项对齐（Kiki 站在画面中央偏小、朝左、唯一一只）。**代价**：全片不再有无角色镜（与 page027–030 四页统一口径） |
| 9 | 待知悉 | **育儿袋镜（S14）是本案最高风险镜**：模型很容易「顺手」往袋里画一只小袋鼠 | 除护栏外，`scene` 与 `motion` 里**双处显式写明**「袋内空无一物、没有任何小动物」，并在 G3 体检（C6）时**列为必查项**；若仍冒出小袋鼠 → `gen_storyboard.py --only shot14 --force` 重出，必要时把 S14 改为「袋口只露一线、主体为妈妈低头」的更保守构图 |
| 10 | 待确认 | 主角名与开场句 | 采用 **Kiki**（本批新增命名，可改）；海报 `raw_text` 无「Today, let's talk about…」句，S01 沿用 page002/page010 的既有开场句作为**补充句 1**（全片仅此 1 句补充） |

**本版无遗留阻断项**：矛盾 1 / 2 / 3 已按决策基线 1–4 与本批专门口径处理完毕，无「待你选」的选项。

---

## 二、屏幕方向锁定（全片不可翻转）

```
【内陆全景】  内陆深处（金合欢树 · 红色巨石 · 远山）← 左 ····· 画面 ····· 右 → 桉树丛 + 水洼（Kiki 出发地）
【跳跃段】    开阔草原 / 沙漠方向 ← 左 ····· 画面 ····· 右 → 桉树荫（回程方向）
```

- **S01–S15**：Kiki 统一朝**左**运动（出场 → 展示身体 → 低头吃草 → 远跳 → 站定远望）
- **S16：全片唯一一次反向** —— 用「**原地转身**」明确交代，之后朝**右**跳回桉树荫
- **S17–S20**：承接 S16 的朝右方向（跳回树荫 → 蹲坐歇息 → 安静下来 → 镜头拉远），不再反向

> 例外镜点名：**仅 S16**（转身朝右）；S17–S20 是 S16 转向后的自然延续，不另计例外。

---

## 三、分镜表（20 镜 / 57.0s）

> 每镜均含 **主体 / 动作 / 镜头 / 衔接** 四要素。单镜连续动作 ≤ 3 个，一镜只讲一件事。

### 第一幕 · 澳洲内陆：出场（红色内陆）｜3 镜 · 8.8s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接（上一镜末帧 → 本镜首帧） | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S01 | 0:00.0–0:03.0 | 3.0 | Kiki 出场（红土平原与桉树） | 干草轻摆 → 尘埃在光里飘过红土 → 平原归于静 | 大远景，平视，缓慢推近 | —（开场） | **Today, let's talk about the kangaroo.**（补充句 1）<br>今天，让我们聊一聊袋鼠。 |
| S02 | 0:03.0–0:05.6 | 2.6 | Kiki 全身 + 桉树丛 | 两条后腿站直、尾巴落地 → 抬头朝左转 → 两只长耳朵抖一下定住 | 中景，平视 | S01 尾「平原归于静」 → 本镜首「Kiki 已站起、头刚抬起」 | **This is a kangaroo.**<br>这是一只袋鼠。 |
| S03 | 0:05.6–0:08.8 | 3.2 | Kiki 头部（两只长耳朵） | 两只长耳朵先后向后、再向前 → 头微歪 → 眨一次眼 | 面部特写，平视 | S02 尾「耳朵抖一下定住」 → 本镜首「耳朵刚开始向后转」 | **The kangaroo has two long ears,**<br>袋鼠有两只长长的耳朵， |

### 第二幕 · 认识袋鼠：身体部位（红土平原）｜4 镜 · 10.8s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S04 | 0:08.8–0:11.2 | 2.4 | 长口鼻部（侧脸） | 长口鼻部向前伸 → 鼻子抽动两下嗅空气 → 头收回定住 | 中近景侧脸 | S03 尾「眨一次眼」 → 本镜首「口鼻部刚开始前伸」 | **one long snout,**<br>一个长长的口鼻部， |
| S05 | 0:11.2–0:14.2 | 3.0 | 两只前爪（爪为主，全身入画） | 两只前爪抬起、在胸前并拢一次 → 小爪子蹭过胸毛 → 停住不动 | 贴地近景（仅前爪入画） | S04 尾「头收回定住」 → 本镜首「前爪刚开始抬起」 | **two front paws,**<br>两只前爪， |
| S06 | 0:14.2–0:17.0 | 2.8 | 两条后腿（后腿为主，全身入画） | 重心压到两条后腿上、肌肉鼓起 → 长脚掌向下压一次 → 放松定住 | 低机位（仅后腿入画） | S05 尾「前爪停住不动」 → 本镜首「重心刚开始下沉」 | **two back legs**<br>两条后腿， |
| S07 | 0:17.0–0:19.6 | 2.6 | Kiki 全身侧面（**尾巴 + 育儿袋同框**） | 重心向后靠到尾巴上、尾巴压地一次 → 直起身、尾巴摊平 → 定住 | 全身侧面，平视 | S06 尾「放松定住」 → 本镜首「身体刚开始后靠」 | **and one strong tail.**<br>一个育儿袋和一条强壮的尾巴。 |

### 第三幕 · 袋鼠的生活（草原与沙漠）｜7 镜 · 19.2s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S08 | 0:19.6–0:22.6 | 3.0 | Kiki 低头吃草 | 前倾把口鼻埋进草丛、啃两口 → 抬一点头嚼动 → 再低头咬一口 | 中景，平视 | S07 尾「定住」 → 本镜首「身体刚开始前倾」 | **Kangaroos eat grass and leaves.**<br>袋鼠吃青草和树叶。 |
| S09 | 0:22.6–0:25.0 | 2.4 | Kiki 全身（远跳腾空） | 两条后腿蹬地起跳 → 空中把身体拉长、尾巴平伸 → 落下出画 | 全身侧面 | S08 尾「再低头咬一口」 → 本镜首「后腿已蹬直、身体离地」 | **They can jump 12 meters far.**<br>它们能跳12 米远。 |
| S10 | 0:25.0–0:27.8 | 2.8 | Kiki（前爪搏斗 + 后腿踢） | 两只前爪抬起连打两下 → 抬起一条后腿踢出一脚 → 落回双脚站定 | 中景，平视 | S09 尾「落下出画」 → 本镜首「已站回地面、前爪刚要抬起」 | **Kangaroos fight with their front paws and kick with their back legs.**<br>它们经常用前爪打架并且用后腿踢。 |
| S11 | 0:27.8–0:30.6 | 2.8 | Kiki（尾巴支撑身体） | 身体慢慢后仰 → 尾巴用力压地、承住全身重量 → 前爪抬起保持一瞬、再晃回双腿 | 中景低机位（侧后方） | S10 尾「落回双脚站定」 → 本镜首「身体刚开始后仰」 | **They use their tails to support their bodies and keep balance.**<br>袋鼠用它们的尾巴来支撑它们的身体并保持平衡。 |
| S12 | 0:30.6–0:33.0 | 2.4 | Kiki + 内陆大远景 | 站定不动、长耳朵随风转动 → 干草成片起伏 → 镜头轻移、画面归于静 | 大远景，缓慢左移 | S11 尾「晃回双腿」 → 本镜首「已站直、耳朵刚转向风来处」 | **Kangaroos live in Australia.**<br>袋鼠生活在澳大利亚。 |
| S13 | 0:33.0–0:35.8 | 2.8 | Kiki + 草原与沙漠交界 | 朝左轻跳两下跨过草与沙的交界 → 停下站直张望 → 定住 | 大远景，缓慢左移 | S12 尾「画面归于静」 → 本镜首「后腿刚蹬地起跳」 | **They like open grasslands and deserts.**<br>它们喜欢开阔的草原和沙漠 |
| S14 | 0:35.8–0:38.8 | 3.0 | Kiki + 育儿袋（**袋内空无一物**） | 抬起一只前爪把袋口轻轻拉开 → 低头往里看、口鼻凑近 → 松手让袋口贴回肚皮 | 中景，平视（身体略转向镜头） | S13 尾「定住」 → 本镜首「前爪刚抬到袋口」 | **Female kangaroos have pouches, which they carry their babies.**<br>雌性袋鼠有育儿袋，它们用育儿袋携带它们的宝宝。 |

### 第四幕 · 远望 · 回桉树荫 · 收束（夕阳）｜6 镜 · 18.2s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S15 | 0:38.8–0:41.6 | 2.8 | Kiki 坐直远望 | 尽量坐高、两只长耳朵前转 → 朝左望远处、慢慢呼气 → 保持姿态 | 中近景，平视 | S14 尾「袋口贴回肚皮」 → 本镜首「身体刚开始坐高」 | *（无字幕 · 晚风与远处虫鸣）* |
| S16 | 0:41.6–0:44.8 | 3.2 | Kiki 全身（**唯一反向**） | **原地转身**（头从左摆到右）→ 朝右跳两步 → 桉树丛在画面里渐渐变大 | 全身侧面，机位固定 | S15 尾「保持姿态」 → 本镜首「身体已转到一半、尾巴指向左」 | *（无字幕 · 转身的落地声）* |
| S17 | 0:44.8–0:47.8 | 3.0 | Kiki 全身（跳回树荫） | 朝右连跳两下、尾巴摆动 → 扬起细尘 → 落进树荫、双脚站稳 | 全身侧面跟移 | S16 尾「桉树丛变大」 → 本镜首「身体已朝右、后腿刚蹬地」 | *（无字幕 · 落地与草叶声）* |
| S18 | 0:47.8–0:51.0 | 3.2 | Kiki 蹲坐歇息 | 向后坐到尾巴上 → 两条后腿向前伸直 → 前爪搭到胸口、长呼一口气 | 中景，平视 | S17 尾「双脚站稳」 → 本镜首「身体刚开始后坐」 | *（无字幕 · 树荫里的安静）* |
| S19 | 0:51.0–0:54.0 | 3.0 | Kiki 头部（安静下来） | 缓慢呼吸、一只耳朵轻颤一下 → 软软眨一次眼 → 眼睛半闭定住 | 中近景，平视 | S18 尾「前爪搭到胸口」 → 本镜首「呼吸刚开始放缓」 | *（无字幕 · 平缓的呼吸）* |
| S20 | 0:54.0–0:57.0 | 3.0 | Kiki + 桉树 + 整片内陆 | 在树荫里静止、胸口轻微起伏 → 镜头缓慢拉远拉高 → 露出金色内陆全景 | 大远景拉远（收尾） | S19 尾「眼睛半闭定住」 → 本镜首「身体已完全静下来」 | *（无字幕 · 晚风与远处鸟鸣）* |

**合计：57.0 秒 / 20 镜**

---

## 四、知识点覆盖核对（海报全部台词）

| 海报台词（`raw_text`，逐字） | 落点 |
|:---|:---:|
| The kangaroo has two long ears, one long snout, two front paws, two back legs and one strong tail. | **S03–S07** ✅（拆 5 镜） |
| This is a kangaroo. | **S02** ✅ |
| Kangaroos fight with their front paws and kick with their back legs. | **S10** ✅ |
| Female kangaroos have pouches, which they carry their babies. | **S14** ✅ |
| Kangaroos live in Australia. | **S12** ✅ |
| They like open grasslands and deserts. | **S13** ✅ |
| kangaroos eat grass and leaves. | **S08** ✅（首字母按规范改为 `Kangaroos`） |
| They can jump 12 meters far. | **S09** ✅ |
| They use their tails to support their bodies and keep balance. | **S11** ✅ |
| *（补充句 1）* Today, let's talk about the kangaroo. | S01 |

**9/9 海报句子全覆盖（100%），共 14 条字幕**（S01 为补充句，句式与 page002/page010 的既有开场句同构，全片仅此 1 句补充）；
**无字幕镜 6 个**（S15 / S16 / S17 / S18 / S19 / S20）。

> 注 1：海报 `raw_text` 里 `The kangaroo has two long ears, one long snout, two front paws, two back legs and one strong tail.` 是一条 5 部位长句，本版按 **page002 的既有口径**拆成 S03–S07 逐部位一镜，**字幕按部位分段、用词逐字不改**（仅加分段逗号），不新增任何词汇。
> 注 2：海报该句**中文**比英文多出「一个育儿袋」（中英不一致），本版**两边都逐字照抄、不互相补齐**；S07 用「尾巴 + 育儿袋同框」的全身侧面把中文那一处也照顾到（见矛盾 3）。
> 注 3：`kangaroos eat grass and leaves.` 首字母小写，按规范 §2.9 修正为 `Kangaroos eat grass and leaves.`，其余逐字照抄（含 `They can jump 12 meters far.` 的原始语序）。

---

## 五、情绪曲线

```
辽阔(内陆日出) → 憨厚(站直出场) → 好奇(长耳朵转动)
  → 灵敏(长口鼻嗅空气) → 小巧(前爪并拢) → 结实(后腿发力) → 稳当(尾巴与育儿袋同框)
  → 满足(低头吃草) → 精彩(一次远跳) → 有劲(前爪搏斗后腿踢) → 平衡(尾巴支撑)
  → 开阔(内陆大远景) → 自由(草原与沙漠) → 温柔(低头看育儿袋)
  → 沉静(坐直远望) → 归属(转身回桉树) → 安心(跳进树荫)
  → 松弛(蹲坐歇息) → 治愈(夕阳里安静下来、镜头拉远)
```

---

## 六、生成参数

| 项 | 值 |
|:---|:---|
| 风格 | **C · 2D+3D 混合**（动漫造型 + 描边 + 3D 打光材质） |
| 角色基准图 | `character/ref.png`（**单角色参考图**：一只 Kiki、全身、平背景；不用三视图直接作参考） |
| 生图模型 | 内网 `qwen-image-2.1`，16:9，standard 档 |
| 生视频模型 | 内网 `h3-ref2v`，**单首帧 + 运动描述**（不用双图锚定，见 `pitfalls.md` #5） |
| 片段规格 | 1344×768 / 24fps，每镜按上表时长（请求取整秒，后期裁到目标时长） |
| 成片规格 | 1344×768 / 24fps / 57.0s / H.264 |
| 字幕 | 白粗体 + 黑描边，英文在上、中文在下 |
| 配音 | 童声（复用 page001/page002 方案：F5-TTS 克隆，流程见 `references/tts-voice.md`；音色需你确认） |
| 配乐 | 木琴风格轻快 BGM（numpy 合成），结尾 6s 渐弱 |

### 风格块（全片逐字复用）

```
Stylised 2.5D cartoon animation. Character designed like 2D anime: clean uniform outlines,
exaggerated cute chibi proportions, big expressive eyes - rendered with 3D lighting and materials:
glossy specular highlights, soft 3D shadows, high saturation, bright punchy colours.
Looks like 2D anime but lit like 3D. Family-friendly children's animation, cinematic 16:9 frame,
no text, no subtitles, no watermark. Warm golden outback sunlight, soft volumetric sunbeams,
gentle rim light on the fur.
```

### 角色块（全片逐字复用）

```
Kiki, a mother kangaroo with a pouch: soft reddish-brown fur with a cream chest and belly, two long
upright ears with pale inner fur, one long snout with a small dark nose, two small front paws, two
big powerful back legs with long feet, one thick strong tail, and a soft forward-facing pouch on her
belly. No collar, no accessories.
```

### 唯一性护栏（由脚本自动追加，逐字复用）

```
EXACTLY ONE character in the entire frame. No second copy of the character, no other animals,
no humans.
```

### 场景块要点（写死方向与道具位置，防跨镜漂移）

```
内陆全景：金合欢树 / 红色巨石 / 远山恒在画面 LEFT；桉树丛 + 水洼恒在画面 RIGHT。
跳跃与远望段：草原 / 沙漠方向恒在画面 LEFT；回程的桉树荫恒在画面 RIGHT。
S07 全身镜：粗壮尾巴伸向画面 RIGHT、育儿袋固定在肚皮正中（两个物件必须同框）。
S14 育儿袋镜：袋内**只有奶白色绒毛衬里、空无一物**；scene 与 motion 双处写明
              「袋内没有任何小动物、没有第二只袋鼠」，G3 体检列为必查项。
局部镜（S05 前爪 / S06 后腿）：scene 里写死「其余部位出画」。
S01 为**角色出场镜**（已按 G3 实拍口径修订）：`scene` 里写「唯一一只」并把主角的位置与朝向写死，不再置 `"guard": false`。
```

### 分组与检查点（`references/staged-generation.md`）

| 组 | 命令 | 出口判据 |
|:--:|:---|:---|
| G2 | `python3 skills/kids-english-video/scripts/gen_character.py --brief pages/page030/brief.json --out pages/page030/character` | `turnaround.png` / `expressions.png` / `ref.png` 三张齐（三视图里**必须只有一只母袋鼠、袋内空的**，否则先修参考图） |
| G3 | `python3 skills/kids-english-video/scripts/gen_storyboard.py --brief pages/page030/brief.json --out pages/page030/storyboard --jobs 3` + `make_sheet.py` | 20 张 `shotNN.png` + `sheet.png`；**G3 后必停人工复核（C6）**，重点查 S01 是否凭空冒出袋鼠、**S14 育儿袋里有没有多出一只小袋鼠**、S05/S06 是否被画成全身、屏幕方向是否左右颠倒 |
| G4 | `gen_clips.py`（**建议独立会话**，2–3 路并行） | 20 段 `clips/shotNN.mp4` |
| G5 | 字幕 / 配音 / 配乐 / 合成 | `final/movie.mp4` |

---

## 七、待办

- [x] 剧本 v2（本文件，20 镜 / 57.0s）
- [x] `brief.json`（机器交接契约，20 镜、时长精确 57.0）
- [ ] 角色定妆（G2）：Kiki 三视图 + 九宫格表情 + 单角色参考图 → 用户确认（检查点 C4 / C5）
- [ ] 分镜图（G3）：20 张首帧 + 分镜板 → **G3 后必停复核（C6）**
- [ ] 视频片段（G4，另一个会话执行）
- [ ] 字幕 / 配音 / 配乐 / 合成（G5）