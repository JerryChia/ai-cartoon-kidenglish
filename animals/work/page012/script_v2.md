# 《小象 Ellie》分镜脚本 · v2（连贯性修订版）

> 依 `skills/kids-english-video`（阶段 1–2：剧本审查 + 连贯性检测）编写
> 原型：`pages/page012/page012.png`「12 关于大象可以教的英语」（12 句英文 + 1 个中文栏目名 + 4 处小图标注）
> 主角：**小象 Ellie**（单独出场）｜风格：**C · 2D+3D 混合**｜生视频：内网 `h3-ref2v`
> 总时长：**57.0 秒 / 20 镜**（每镜 2.6–3.4s，均值 2.85s）｜上限 60s

---

## 一、审查与矛盾清单（需你决策）

| # | 类型 | 问题 | 处理 / 待定 |
|:--:|:--:|:---|:---|
| 1 | **阻断（已处理）** | 海报主图是一头**写实成年大象照片**，右侧还配了 4 张真实象照片；而底部又配**真实小象照片**，「成年 / 幼体」两套造型且全是照片级 | 按**决策基线 1 + 4**：主角定为**幼体 + 卡通化**（Ellie，一只胖乎乎的小象），全片只有她一只。**代价**：海报里 `long teeth` / `long tail` / `biggest animals` 的「长 / 大」只能靠**构图**表现（S01 象牙近景、S09 侧后方尾巴中近景、S20 大远景对比），不能靠真实体型比例 |
| 2 | **阻断（已处理）** | `Look at the baby elephants, we call them calves.` 的海报配图是**两只打闹的真实小象**（复数 + 成年体型） | 按**画面不出现第二只动物**：字幕**逐字保留**，画面始终只有 Ellie 一只幼象，「复数 / 群体」语义由旁白承载（同 page011 决策基线 2）。**代价**：`calves` 的群体感只剩旁白，画面不新增第二只象 |
| 3 | **决策基线 2（字幕不改）** | 海报原句全是泛指复数（`The elephant` / `Elephants` / `They`），护栏下全片只有一只象 | **字幕逐字保留**，画面**始终只有 Ellie 一只**；不出现第二只象、不出现任何其它动物 |
| 4 | **阻断（已处理）** | 海报顶部 `12 关于大象可以教的英语` 是**中文栏目名 + 数字徽章**（画面文字） | 按**画面禁出现任何文字 / 招牌 / 地图**：该栏目名**不作为台词、不进字幕**，仅作为本项目的选题说明。**代价**：栏目名信息不进成片（与 page011 同一口径） |
| 5 | 长句拆分（已处理） | `The elephant has two eyes, two large ears, one long nose, two tusks and one long tail.` = **5 个身体部位信息点**，一镜讲不完 | 按 page002 / page011 既有口径拆成 **S05–S09** 逐部位一镜（眼睛 / 大耳朵 / 长鼻子 / 象牙 / 尾巴），**字幕按部位分段、用词逐字不改**（仅加分段逗号：`two tusks` 片段保留原词，把 `and` 留给 `and one long tail.`） |
| 6 | 拆分（已处理） | `Elephants like to eat grass, leaves, fruits and flowers.` 含**草 / 树叶 / 水果 / 花朵**四个信息点 | 拆 **S11**（草 + 树叶，带字幕）+ **S12**（水果 + 花朵，带字幕），并加 **S13**（无字幕「闻小花」动作镜）把「吃」过渡到「玩」 |
| 7 | 重复内容（已处理） | 海报「象牙」出现两次（顶部 `The elephant has two long teeth, we call them tusks.` 与身体部位句中的 `two tusks`），「鼻子」也出现两次（`one long nose` 与 `The elephant has a long nose, we call it trunk.`） | 按 `raw_text` 顺序**两处都保留、不删句**，靠画面区分：S01 是「**命名式象牙近景**」、S08 是「部位巡视里的一瞥」；S07 是「鼻子卷动」、S14 是「**象鼻命名 + 伸进水里吸水**」。**代价**：叙事上略重复，但海报原样如此 |
| 8 | 可执行性（已处理） | `two tusks` / `and one long tail.` 若写成「只有象牙 / 只有尾巴」的极特写，视觉模型最多只能给到**头部 / 侧后方近景**（`pitfalls.md` 极特写边界） | S08 写「**头部中近景 + 两根小象牙迎光**」，S09 写「**侧后方中近景（臀与尾入画）**」，均**不写「只有象牙 / 只有尾巴」** |
| 9 | 视觉流（已处理） | 旧稿 `script.md`（v1，18 镜）未定义屏幕方向，「走向水洼 / 回到草原」容易左右漂移；且 v1 结尾是**大小象同框** | 本版锁定单轴线（**水恒在左 / 陆恒在右**），**S19 是全片唯一一次反向**并用「水中原地转身」明确交代，已在 `screen_direction` 点名；v1 的「大小象同框结尾」违反单角色护栏，**已删** |
| 10 | 待知悉 | 自动护栏 `EXACTLY ONE character in the entire frame…` 与海报的复数句有字面张力 | 已按矛盾 2 / 3 处理：护栏保留（全片唯一硬护栏），字幕逐字不改，取舍写在本表 |
| 11 | 待确认 | 主角名 | 采用 **Ellie**（本批新增命名，可改）；海报 `raw_text` **无缺失句**，全片**不新增任何补充句** |

**本版无遗留阻断项**：矛盾 1 / 2 / 4 已按决策基线 1–4 处理完毕，无「待你选」的选项。

---

## 二、屏幕方向锁定（全片不可翻转）

```
【全片单轴线】水（水洼 / 芦苇 / 睡莲 / 深水 / 水面反光）        ← 左 ····· 画面 ····· 右 → 陆（泥岸 + 干草 + 金合欢树 + 枯枝 + 低矮灌木 + 远山）
```

- **S01–S18**：Ellie 与视线统一朝**左**（朝水洼 / 朝草原深处），身体朝向与镜头方向一致
- **S19：全片唯一一次反向** —— 用「**水中原地转身**」明确交代（头从左摆到右），之后朝**右**迈两步走向泥岸
- **S20**：承接 S19 的朝右方向（站在开阔草原上抬头远望），不再反向

> 例外镜点名：**仅 S19**（转身朝右）；S20 是 S19 转向后的自然延续，不另计例外。

---

## 三、分镜表（20 镜 / 57.0s）

> 每镜均含 **主体 / 动作 / 镜头 / 衔接** 四要素。单镜连续动作 ≤ 3 个，一镜只讲一件事。

### 第一幕 · 开场：象牙命名 → 走近水洼 → 自我介绍｜4 镜 · 11.8s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接（上一镜末帧 → 本镜首帧） | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S01 | 0:00.0–0:03.0 | 3.0 | Ellie 头部侧脸 + **两根小象牙** | 侧脸静立不动 → 鼻尖抬起一点、两根小象牙迎光 → 落定 | 特写（头部侧脸，缓推） | —（开场） | **The elephant has two long teeth, we call them tusks.**<br>大象有两颗长长的牙齿，我们称之为象牙。 |
| S02 | 0:03.0–0:06.2 | 3.2 | Ellie 全身（草原走向水洼） | 朝左迈步走向水洼、鼻子随步摆 → 保持匀速 → 放慢、在水边停住 | 大远景，平视，缓慢推近 | S01 尾「落定」 → 本镜首「已起步、前脚刚离地」 | **Today, let's talk about the elephant.**<br>今天，让我们聊一聊大象。 |
| S03 | 0:06.2–0:09.0 | 2.8 | Ellie 全身（正脸对镜头） | 站在水边不动 → 头转正对镜头、眨一次眼 → 鼻尖卷起定住 | 中景，平视，缓慢推近 | S02 尾「水边停住」 → 本镜首「身体已朝左、头刚开始转正」 | **This is an elephant.**<br>这是一头大象。 |
| S04 | 0:09.0–0:11.8 | 2.8 | Ellie 头部 + **扬起的象鼻** | 长鼻子举到脸前 → 鼻尖卷成小喇叭、嘟嘟一叫 → 放下鼻子笑定 | 中近景，平视，缓慢推近 | S03 尾「鼻尖卷起定住」 → 本镜首「鼻子刚举到脸前」 | **The elephant says toot toot.**<br>大象的叫声是嘟嘟嘟嘟。 |

### 第二幕 · 认识大象：五个身体部位（水洼边）｜5 镜 · 13.0s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S05 | 0:11.8–0:14.4 | 2.6 | **两只圆眼睛**（正脸偏左） | 眼睛慢慢眨一次 → 瞳孔在暖光里放大 → 看向左前方定住 | 近景（正脸偏左） | S04 尾「放下鼻子笑定」 → 本镜首「眼睛刚要眨」 | **The elephant has two eyes,**<br>大象有两只眼睛， |
| S06 | 0:14.4–0:17.0 | 2.6 | **两只大耳朵**（张开） | 两耳向前收 → 向外扇一次、阳光透过薄边 → 张开定住 | 中近景（头部居中） | S05 尾「看向左前方定住」 → 本镜首「耳朵刚开始向前收」 | **two large ears,**<br>两只大耳朵， |
| S07 | 0:17.0–0:19.6 | 2.6 | **一个长鼻子**（卷动） | 鼻子向下伸开 → 鼻尖向内卷两圈 → 卷停 | 近景（象鼻占中） | S06 尾「耳朵张开定住」 → 本镜首「鼻子刚向下伸开」 | **one long nose,**<br>一个长鼻子， |
| S08 | 0:19.6–0:22.2 | 2.6 | Ellie 头部 + **两根小象牙** | 鼻子抬开、露出嘴边 → 头略转、两根小象牙迎光 → 保持定住 | 中近景（头部侧脸） | S07 尾「卷停」 → 本镜首「鼻子刚抬开」 | **two tusks**<br>两根象牙 |
| S09 | 0:22.2–0:24.8 | 2.6 | **一条小尾巴**（侧后方） | 尾巴甩向一侧 → 左右甩两下 → 垂落静止、水圈散开 | 侧后方中近景（臀与尾入画） | S08 尾「保持定住」 → 本镜首「尾巴刚甩出」 | **and one long tail.**<br>和一条长尾巴。 |

### 第三幕 · 灰色与食物（草原）｜4 镜 · 11.6s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S10 | 0:24.8–0:27.6 | 2.8 | Ellie 全身（泥岸静立） | 全身站定不动 → 头慢慢转向镜头、两耳张开 → 暖光落在灰皮上定住 | 中景，平视，缓慢推近 | S09 尾「尾巴垂落静止」 → 本镜首「已站直、头刚开始转」 | **Elephants are grey.**<br>大象是灰色的。 |
| S11 | 0:27.6–0:30.8 | 3.2 | Ellie 头部 + 青草 | 鼻子卷住一丛青草 → 拔起送进嘴里嚼两下 → 几根草露在嘴边定住 | 中景，平视 | S10 尾「暖光落定」 → 本镜首「鼻子刚卷住草」 | **Elephants like to eat grass, leaves,**<br>大象喜欢吃草、树叶， |
| S12 | 0:30.8–0:33.8 | 3.0 | Ellie 头部 + 树叶 / 果子 / 小花 | 鼻子托起一束绿叶和一颗红果 → 送进嘴里 → 再卷起一朵小花举在鼻尖定住 | 近景，平视 | S11 尾「草露在嘴边定住」 → 本镜首「鼻子刚托起绿叶」 | **fruits and flowers.**<br>水果和花朵。 |
| S13 | 0:33.8–0:36.4 | 2.6 | Ellie 头部 + **鼻尖的小花** | 鼻尖举着小花凑到眼前 → 轻轻嗅、眼睛半闭 → 让小花飘落定住 | 近景，平视 | S12 尾「小花举在鼻尖定住」 → 本镜首「小花已在鼻尖、刚要凑近」 | *（无字幕 · 轻嗅声）* |

### 第四幕 · 象鼻 · 大耳朵 · 扇耳降温（回到水洼）｜4 镜 · 11.4s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S14 | 0:36.4–0:39.4 | 3.0 | **象鼻伸进水里**（长鼻子） | 鼻子探进水面 → 鼻尖卷起舀一口水 → 抬起来滴着水送到嘴边定住 | 近景（象鼻入水） | S13 尾「小花飘落定住」 → 本镜首「鼻子刚探到水面」 | **The elephant has a long nose, we call it trunk.**<br>大象有一个长鼻子，我们称之为象鼻。 |
| S15 | 0:39.4–0:42.2 | 2.8 | **两只大耳朵全开** | 两耳慢慢张开到最大 → 缓慢扇一次、阳光透薄边 → 保持全开定住 | 中景，平视，缓慢推近 | S14 尾「水滴送到嘴边定住」 → 本镜首「耳朵刚开始张开」 | **Elephants have large ears.**<br>大象有大耳朵。 |
| S16 | 0:42.2–0:45.2 | 3.0 | 头部 + 双耳**快速扇动** | 两耳快速前后扇动、扬起细尘 → 保持扇动 → 放慢停住 | 中近景，平视 | S15 尾「耳朵全开定住」 → 本镜首「耳朵刚开始加速扇动」 | **They keep cool by flapping them.**<br>它们通过扇动耳朵来保持凉爽。 |
| S17 | 0:45.2–0:47.8 | 2.6 | Ellie 半身浸水（**喷水**） | 齐膝走进浅水 → 长鼻子高举、喷出一弧细水 → 甩一次头定住 | 中景，平视 | S16 尾「扇动停住」 → 本镜首「前脚刚踏入浅水」 | *（无字幕 · 喷水声）* |

### 第五幕 · 幼崽与最大（草原 · 夕阳）｜3 镜 · 9.2s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S18 | 0:47.8–0:50.8 | 3.0 | Ellie 全身（**小跑过来**） | 甩着小鼻子朝镜头小跑 → 耳朵一颠一颠、尘土扬起 → 停步抬头定住 | 中景，平视，缓慢推近 | S17 尾「甩头定住」 → 本镜首「已起步、前脚刚离地」 | **Look at the baby elephants, we call them calves.**<br>看那些小象，我们称之为幼崽。 |
| S19 | 0:50.8–0:53.6 | 2.8 | Ellie 全身（**唯一反向**） | **水中原地转身**（头从左摆到右）→ 水圈与水珠散开 → 朝右迈两步 | 中景，平视，跟随 | S18 尾「停步抬头定住」 → 本镜首「身体已转到一半、小尾巴甩向外侧」 | *（无字幕 · 涉水声）* |
| S20 | 0:53.6–0:57.0 | 3.4 | Ellie + 整片草原（**远景对比**） | 站在开阔草地中央不动 → 慢慢抬头抬鼻、望向远方 → 保持定住 | 大远景，缓慢拉远 | S19 尾「朝右迈两步」 → 本镜首「已站在草地中央、头刚要抬」 | **Elephants are the biggest animals on the land.**<br>大象是陆地上最大的动物。 |

**合计：57.0 秒 / 20 镜**

---

## 四、知识点覆盖核对（海报全部台词）

| 海报台词（`raw_text`，逐字） | 落点 |
|:---|:---:|
| The elephant has two long teeth, we call them tusks. | **S01** ✅ |
| 12 关于大象可以教的英语（中文栏目名 + 数字徽章） | **不进字幕**（画面禁文字，见矛盾 4） |
| Today, let's talk about the elephant. | **S02** ✅ |
| This is an elephant. | **S03** ✅ |
| The elephant says toot toot. | **S04** ✅ |
| The elephant has two eyes, two large ears, one long nose, two tusks and one long tail. | **S05–S09** ✅（拆 5 镜） |
| Elephants are grey. | **S10** ✅ |
| Elephants like to eat grass, leaves, fruits and flowers. | **S11–S12** ✅（+ S13 无字幕动作镜） |
| The elephant has a long nose, we call it trunk. | **S14** ✅ |
| Elephants have large ears. | **S15** ✅ |
| They keep cool by flapping them. | **S16** ✅ |
| Look at the baby elephants, we call them calves. | **S18** ✅ |
| Elephants are the biggest animals on the land. | **S20** ✅ |

**12/12 英文句子全覆盖（100%），共 17 条字幕**（**不新增任何补充句**：海报 `raw_text` 无缺句；中文栏目名按矛盾 4 不进字幕）；
**无字幕镜 3 个**（S13 / S17 / S19），满足「无字幕镜 ≥ 3」的口径。

> 注 1：`The elephant has two eyes, two large ears, one long nose, two tusks and one long tail.` 是一条 5 部位长句，按 page002 / page011 既有口径拆成 S05–S09 逐部位一镜，**字幕按部位分段、用词逐字不改**（仅加分段逗号；`two tusks` 保留原词，`and` 留给 `and one long tail.`）。
> 注 2：字幕顺序**与 `raw_text` 从上到下的顺序完全一致**（1→12 句依次落位）；S13 / S17 / S19 是无字幕动作镜，只插在句与句之间，不改句序。
> 注 3：海报有「象牙」「鼻子」各重复两次（矛盾 7），两处均保留落位（象牙 S01 + S08；鼻子 S07 + S14）。

---

## 五、情绪曲线

```
特写悬念(象牙迎光) → 辽阔(草原走向水洼) → 友好(正脸自我介绍) → 开心(扬鼻嘟嘟)
  → 好奇(圆眼睛) → 憨萌(大耳朵张开) → 灵活(象鼻卷动) → 神气(小象牙) → 俏皮(小尾巴)
  → 厚重(灰皮全身) → 满足(卷青草吃) → 香甜(叶果花) → 温柔(闻小花)
  → 清凉(象鼻舀水) → 神气(大耳朵全开) → 凉快(扇耳扬尘) → 爽快(喷水)
  → 欢快(小跑过来) → 悠然(水中转身) → 壮阔(大远景缓拉)
```

---

## 六、生成参数

| 项 | 值 |
|:---|:---|
| 风格 | **C · 2D+3D 混合**（动漫造型 + 描边 + 3D 打光材质） |
| 角色基准图 | `character/ref.png`（**单角色参考图**：一只 Ellie、全身、平背景；不用三视图直接作参考） |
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
no text, no subtitles, no watermark. Warm golden afternoon sunlight, soft volumetric sunbeams,
gentle rim light on the dusty grey skin.
```

### 角色块（全片逐字复用）

```
Ellie, a chubby baby elephant: a small round slate-grey body with soft dusty-grey wrinkled skin,
a pair of huge floppy fan-shaped ears, a long flexible trunk curling up at the tip, two big round
dark eyes with bright white highlights, two tiny white tusks just poking out beside her mouth,
a thin little tail with a tuft, and four short sturdy legs. No collar, no accessories.
```

### 唯一性护栏（由脚本自动追加，逐字复用）

```
EXACTLY ONE character in the entire frame. No second copy of the character, no other animals,
no humans.
```

### 场景块要点（写死方向与道具位置，防跨镜漂移）

```
全片单轴线：水（水洼 / 芦苇 / 睡莲 / 深水 / 水面反光）恒在画面 LEFT；陆（泥岸 + 干草 +
  金合欢树 + 枯枝 + 低矮灌木 + 远山）恒在画面 RIGHT。
局部镜（S05 眼睛 / S06 大耳朵 / S07 象鼻 / S08 小象牙 / S09 尾巴）：scene 里写死「该部位最显眼、
  其余部位出画或虚化」，但**不写「只有象牙 / 只有尾巴」式极特写**（视觉模型最多给到头部 / 侧后方近景）。
涉水镜（S14 / S17）：scene 里写死「前腿已在水里 / 齐膝浸水」，水洼仍在画面 LEFT。
方向镜（S19）：scene 里写死「身体正从朝左转到朝右」，是本片唯一反向镜；S20 承接朝右。
```

### 分组与检查点（`references/staged-generation.md`）

| 组 | 命令 | 出口判据 |
|:--:|:---|:---|
| G2 | `python3 skills/kids-english-video/scripts/gen_character.py --brief pages/page012/brief.json --out pages/page012/character` | `turnaround.png` / `expressions.png` / `ref.png` 三张齐 |
| G3 | `python3 skills/kids-english-video/scripts/gen_storyboard.py --brief pages/page012/brief.json --out pages/page012/storyboard --jobs 3` + `make_sheet.py` | 20 张 `shotNN.png` + `sheet.png`；**G3 后必停人工复核（C6）**，重点查 S05–S09 是否被画成全身、S17 是否整只都在水上、S19 方向是否左右颠倒 |
| G4 | `gen_clips.py`（**建议独立会话**，2–3 路并行） | 20 段 `clips/shotNN.mp4` |
| G5 | 字幕 / 配音 / 配乐 / 合成 | `final/movie.mp4` |

---

## 七、待办

- [x] 剧本 v2（本文件，20 镜 / 57.0s）
- [x] `brief.json`（机器交接契约，20 镜、时长精确 57.0）
- [ ] 角色定妆（G2）：Ellie 三视图 + 九宫格表情 + 单角色参考图 → 用户确认（检查点 C4 / C5）
- [ ] 分镜图（G3）：20 张首帧 + 分镜板 → **G3 后必停复核（C6）**
- [ ] 视频片段（G4，另一个会话执行）
- [ ] 字幕 / 配音 / 配乐 / 合成（G5）