# 《小母鸡的午后》分镜脚本 · v2（连贯性修订版）

> 依 `skills/kids-english-video`（G1：剧本审查 + 连贯性检测）重写，替换 `pages/page007/script.md`（旧 18 镜草稿，保留不删）
> 原型：`pages/page007/page007.png`「07 关于鸡可以教的英语」（海报 11 句英文）
> 主角：**棕白花母鸡 Penny**（单独出场）｜风格：**C · 2D+3D 混合**｜生视频：内网 `h3-ref2v`
> 总时长：**57.0 秒 / 21 镜**（每镜 2.4–3.0s，均值 2.71s）｜上限 60s

---

## 一、审查与矛盾清单（需你决策）

| # | 类型 | 问题 | 处理 / 代价 |
|:--:|:--:|:---|:---|
| 1 | **阻断（已处理）** | 旧稿 S17/S18 的「一群小黄鸡跑过来 → 母鸡带着小鸡们」需要第二、第三只动物；§5.1 规定全片**只有一个角色** | **删除小鸡桥段**，改为同一只母鸡的温情收束（S18 走向草窝 → S19 卧进草窝 → S20 望向远处夕阳 → S21 拉远）。代价：海报 `chick` 那句只能用**道具暗示**（草窝 + 一颗蛋），画面不出现小鸡 |
| 2 | **阻断（已处理）** | 海报本身有**三种鸡**（rooster / hen / chick），而全片只有一只母鸡。公鸡专属句 `The rooster has one red comb...` / `This is a boy chicken; we call it rooster.` / `The rooster says cock-a-doodle-doo.` / `The rooster's tail is bigger than the hen's.`，以及对比句 `The hen has a small comb, and the rooster has a big one.` 共 5 句 | 按 §2.8「100% 覆盖」**原句保留为字幕**，画面落在 Penny 自己的对应部位上（S04–S09 的鸡冠/垂肉/喙/翅膀/腿/尾，S10–S13 的身份与对比）。代价：**字幕讲"公鸡"、画面是"母鸡"**，字幕—画面不完全对齐，需你接受；若要严格对齐只能破例引入第二只角色（违反 §5.1）或删句（违反 §2.8） |
| 3 | **阻断（已处理）** | 海报长句 `The rooster has one red comb, one red wattle, one sharp beak, two wings, two legs and one big tail.` 共 18 词，单镜需 5s+（超 3.4s 上限），且一镜塞 6 个部位 = 动作过载 | **拆成 S04–S09 六镜**，逐镜一个部位（与 page002 把身体长句拆 5 镜同法）。代价：+5 镜 |
| 4 | 已处理 | 旧稿全部台词都不是海报原文（`This is a chicken.` / `The chicken says cluck cluck.` / `two round eyes.` / `and a pointy beak.` / `It has feathers.` / `It has two wings.` / `and two feet.` / `Chickens eat worms and seeds.` / `A baby chicken is called a chick.` / `These are baby chickens; we call them chicks.`），共 10 句自造台词 | 一律替换为海报原句；海报没有"羽毛/眼睛"句，旧稿的 `It has feathers.` / `two round eyes.` 直接删除。代价：知识点与旧稿不同 |
| 5 | 已处理 | 旧稿「清晨阳光」，与同批 page002 的「温暖金色午后」不一致 | 统一为**金色午后阳光**（写进风格块）。代价：与旧稿光影描述不同 |
| 6 | 已处理 | 旧稿 S01「鸡舍的门动了动、母鸡走出来」与 S02「从鸡舍走出来」重复 | S01 首帧只保留"站在鸡舍门口、一脚刚跨出门槛"，出场动作全部交给 S02 完成 |
| 7 | 需确认 | `The rooster says cock-a-doodle-doo.`（打鸣）在生物学上由公鸡完成，母鸡不打鸣 | 画面改为**抬头张嘴大声叫**（不做仰头长鸣的公鸡姿势），字幕原句不动。代价：动作与"打鸣"的典型姿态略有出入 |
| 8 | 已处理 | 海报中文 `Their beaks are very sharp.` 配的中文是「它们的特别锋利。」（漏了"嘴"字） | 英文原样保留；中文按语义补为「它们的嘴特别锋利。」（属明显缺字修正） |
| 9 | 已处理 | 海报页眉「07 关于鸡可以教的英语」与单词标签 `rooster` / `hen` / `chick` | 页眉是标题、不是句子，不落字幕；三个标签已分别含在 S10 / S02 / S18 的句子里，不单独占镜（与 page002 处理 `puppy` 一致） |

---

## 二、屏幕方向锁定（全片不可翻转）

```
【农家院子】
   草地深处 / 食盆 / 谷粒与虫子 / 草窝 / 远处夕阳  ← 左 ····· 画面 ····· 右 →  木栅栏 + 红顶鸡舍（家）
```

- Penny 全片**面朝左**：朝草地、朝食物、朝草窝、朝夕阳；所有位移都**向左**。
- **唯一例外镜：S02** —— 结尾 Penny 转头回看镜头（头转向**右后方**），在 S02 的 `motion` 里用「转头回看」明确交代；S03 起立即恢复朝左，此后全片不再有反向。
- 全片**没有**向右的位移镜，因此不需要任何"转身"交代。
- 道具位置写死：食盆 / 谷粒 / 虫子 / 草窝恒在**左**，木栅栏与红顶鸡舍恒在**右**，跨镜不漂移。

---

## 三、分镜表（21 镜 / 57.0s）

> 每镜均含 **主体 / 动作（起→中→止）/ 镜头 / 衔接** 四要素；单镜连续动作不超过 3 个。

### 第一幕 · 出场（农家院子）｜3 镜 · 8.8s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接（上一镜末帧 → 本镜首帧） | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S01 | 0:00.0–0:03.0 | 3.0 | 院子 + Penny 全身 | 站在鸡舍门口、一脚刚跨过门槛 → 走下门槛 → 向左迈两步 → 停步抬头 | 大远景，平视，缓慢推近 | —（开场） | **Today, let's talk about the chicken.**<br>今天，让我们聊一聊鸡。 |
| S02 | 0:03.0–0:06.0 | 3.0 | Penny 全身 | 向左走两步 → 站定 → 转头回看镜头（唯一例外，已交代）→ 尾羽轻弹一下 | 中景，平视 | S01 尾"站定抬头" → 本镜首"已起步、身体朝左" | **This is a girl chicken; we call it hen.**<br>这是一只雌性的鸡，我们叫它母鸡。 |
| S03 | 0:06.0–0:08.8 | 2.8 | 头 / 颈 | 张嘴 → 咯咯叫三声（喉羽一鼓一鼓）→ 闭嘴眨眼 | 头部特写，平视 | S02 尾"转头回看镜头" → 本镜首"头已转回、嘴刚张开" | **The hen says cluck cluck.**<br>母鸡说咯咯。 |

### 第二幕 · 认识身体（逐部位）｜6 镜 · 14.4s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S04 | 0:08.8–0:11.2 | 2.4 | 红鸡冠 | 低头 → 抬头 → 鸡冠轻晃两下后立稳 | 头顶微距 | S03 尾"闭嘴眨眼" → 本镜首"头刚开始低" | **The rooster has one red comb,**<br>公鸡有一个红色鸡冠、 |
| S05 | 0:11.2–0:13.6 | 2.4 | 红垂肉 | 头微转向左 → 咯咯一声 → 垂肉摆动后停住 | 下颌微距 | S04 尾"鸡冠立稳" → 本镜首"头刚开始转" | **one red wattle,**<br>一个红色垂肉、 |
| S06 | 0:13.6–0:16.0 | 2.4 | 尖嘴 | 张嘴 → 向左下方啄一下（啄空）→ 抬头闭嘴 | 喙部微距 | S05 尾"垂肉停住" → 本镜首"嘴刚张开" | **one sharp beak,**<br>一个尖尖的嘴、 |
| S07 | 0:16.0–0:18.4 | 2.4 | 翅膀 | 双翅张开 → 扑腾两下（扬起细尘）→ 收回贴紧身体 | 中近景，侧身 | S06 尾"抬头闭嘴" → 本镜首"双翅刚开始张开" | **two wings,**<br>两个翅膀、 |
| S08 | 0:18.4–0:20.8 | 2.4 | 两条腿 | 抬右脚 → 向左迈一步 → 踩实、重心前移 | 低机位近景（贴地） | S07 尾"双翅收回贴紧" → 本镜首"右脚刚离地" | **two legs**<br>两个腿 |
| S09 | 0:20.8–0:23.2 | 2.4 | 小扇尾 | 尾羽抬高 → 快速抖两下 → 落回原位 | 侧后方中景 | S08 尾"重心已前移" → 本镜首"尾羽刚抬起" | **and one big tail.**<br>和一个大尾巴。 |

### 第三幕 · 公鸡与母鸡（知识点）｜5 镜 · 13.8s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S10 | 0:23.2–0:26.0 | 2.8 | 全身 | 挺胸 → 脖子尽量伸长、保持一瞬 → 落回双脚站定 | 中景，平视 | S09 尾"尾羽落回" → 本镜首"胸刚开始挺起" | **This is a boy chicken; we call it rooster.**<br>这是一只雄性的鸡，我们叫它公鸡。 |
| S11 | 0:26.0–0:28.8 | 2.8 | 头 / 颈 | 抬头 → 张嘴大声叫一声（喉羽鼓起）→ 低头闭嘴 | 头颈特写，平视 | S10 尾"落回站定" → 本镜首"头刚开始抬" | **The rooster says cock-a-doodle-doo.**<br>公鸡说喔喔喔。 |
| S12 | 0:28.8–0:31.6 | 2.8 | 小鸡冠 | 头歪向一侧 → 歪向另一侧（两个角度展示小鸡冠）→ 摆正、眨眼 | 头顶微距 | S11 尾"低头闭嘴" → 本镜首"头刚开始歪" | **The hen has a small comb, and the rooster has a big one.**<br>母鸡有一个小小的鸡冠，公鸡有一个大大的鸡冠。 |
| S13 | 0:31.6–0:34.4 | 2.8 | 小尾巴 | 尾羽抬高 → 张开成小扇 → 收拢、低头看自己的尾 | 侧面中景 | S12 尾"摆正眨眼" → 本镜首"尾羽刚开始抬" | **The rooster's tail is bigger than the hen's.**<br>公鸡的尾巴比母鸡的更大。 |
| S14 | 0:34.4–0:37.0 | 2.6 | 尖嘴 + 谷粒 | 抬喙 → 对着石头上的谷粒连啄三下 → 谷粒裂开、抬头吞下 | 喙部微距 | S13 尾"低头看尾" → 本镜首"头已抬起、喙刚下压" | **Their beaks are very sharp.**<br>它们的嘴特别锋利。 |

### 第四幕 · 找食（草地）｜3 镜 · 8.6s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S15 | 0:37.0–0:40.0 | 3.0 | 头 / 喙 + 食物 | 连啄三颗谷粒 → 咬一口草 → 叼住小虫子、抬头闭嘴 | 贴地中近景 | S14 尾"抬头吞下" → 本镜首"头已低下、喙对着谷粒" | **They eat grains, grass and worms.**<br>它们吃谷粒、草和虫子。 |
| S16 | 0:40.0–0:42.6 | 2.6 | 脚 / 地面 | 右脚向后刨两下（土块飞起）→ 头低下 → 盯住刨开的土 | 低机位近景 | S15 尾"抬头闭嘴" → 本镜首"右脚刚离地" | *（无字幕 · 沙土摩擦声）* |
| S17 | 0:42.6–0:45.6 | 3.0 | 喙 + 虫子 | 一口咬住虫子 → 抬头 → 仰头吞下 → 甩掉喙上的土 | 贴地微距 | S16 尾"盯住刨开的土" → 本镜首"喙已夹住虫子" | *（无字幕 · 吞咽声）* |

### 第五幕 · 收束（草窝）｜4 镜 · 11.4s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S18 | 0:45.6–0:48.4 | 2.8 | 全身 + 草窝 | 向左走两步到草窝旁 → 低头探进窝里看 → 抬头轻咯咯一声 | 中景，平视 | S17 尾"甩掉喙上的土" → 本镜首"已迈步向左、头正抬起" | **Look, this is a baby chicken; we call it chick.**<br>看，这是一只小鸡宝宝；我们称之为雏鸡。 |
| S19 | 0:48.4–0:51.2 | 2.8 | 全身 + 草窝 | 跨进草窝 → 身子蹲卧到草上、双脚收到身下 → 抖松羽毛、坐定 | 中景，平视 | S18 尾"抬头轻咯咯" → 本镜首"一只脚已跨进窝沿" | *（无字幕 · 草秆窸窣声）* |
| S20 | 0:51.2–0:54.0 | 2.8 | 全身（窝中） | 抬头望向左边远处的草地 → 缓慢眨眼两次 → 头略低、轻咯咯一声 | 中远景，平视，金色时刻 | S19 尾"坐定不动" → 本镜首"头刚开始抬起" | *（无字幕 · 远处鸟鸣）* |
| S21 | 0:54.0–0:57.0 | 3.0 | 全身 + 整个院子 | 眼睛眯成满足的细缝 → 喙埋进胸羽、缓慢呼吸；镜头缓慢拉远露出整个午后院子 | 大远景缓慢拉远 | S20 尾"头略低、轻咯咯" → 本镜首"眼睛刚开始眯起" | *（无字幕 · 结尾画面）* |

**合计：57.0 秒 / 21 镜**

---

## 四、知识点覆盖核对（海报全部台词）

| 海报台词 | 落点 |
|:---|:---:|
| Today, let's talk about the chicken. | S01 ✅ |
| This is a girl chicken; we call it hen. | S02 ✅ |
| The hen says cluck cluck. | S03 ✅ |
| The rooster has one red comb, | S04 ✅ |
| one red wattle, | S05 ✅ |
| one sharp beak, | S06 ✅ |
| two wings, | S07 ✅ |
| two legs | S08 ✅ |
| and one big tail. | S09 ✅ |
| This is a boy chicken; we call it rooster. | S10 ✅ |
| The rooster says cock-a-doodle-doo. | S11 ✅ |
| The hen has a small comb, and the rooster has a big one. | S12 ✅ |
| The rooster's tail is bigger than the hen's. | S13 ✅ |
| Their beaks are very sharp. | S14 ✅ |
| They eat grains, grass and worms. | S15 ✅ |
| Look, this is a baby chicken; we call it chick. | S18 ✅ |
| （页眉）07 关于鸡可以教的英语 | 标题、非句子 → 不落字幕 |
| 单词标签 `rooster` / `hen` / `chick` | 已含在 S10 / S02 / S18 的句子里 → 不单独占镜 |

> 拼接自检：S04–S09 的六个片段按序拼回 = `The rooster has one red comb, one red wattle, one sharp beak, two wings, two legs and one big tail.`（与海报逐字一致）。

**11/11 全覆盖，16 条字幕，无字幕镜 5 个（S16 / S17 / S19 / S20 / S21）。**

---

## 五、情绪曲线

```
宁静(院子开场) → 亲切(出场/自我介绍) → 好奇(逐部位展示)
  → 自信(挺胸) → 响亮(大声叫) → 认真(啄谷粒)
  → 满足(吃谷粒/草/虫子) → 专注(刨土) → 得意(叼住虫子)
  → 温柔(走向草窝) → 安心(卧进草窝) → 治愈(夕阳里安静下来 + 拉远)
```

---

## 六、生成参数

| 项 | 值 |
|:---|:---|
| 风格 | **C · 2D+3D 混合**（动漫造型 + 描边 + 3D 打光材质） |
| 角色基准图 | `pages/page007/character/penny_ref.png`（**单角色参考图**：一只、全身、平背景；不用三视图直接作参考） |
| 生图模型 | 内网 `qwen-image-2.1`，16:9，standard 档 |
| 生视频模型 | 内网 `h3-ref2v`，**单首帧 + 运动描述**（不用双图锚定，见 `references/pitfalls.md` #5） |
| 片段规格 | 1344×768 / 24fps，每镜按分镜表时长（请求取整秒，后期裁到目标时长） |
| 成片规格 | 1344×768 / 24fps / 57.0s / H.264 |
| 字幕 | 白粗体 + 黑描边，英文在上、中文在下 |
| 配音 | 童声（复用 page001 方案：F5-TTS 克隆，流程见 `references/tts-voice.md`；音色需你确认） |
| 配乐 | 木琴风格轻快 BGM（numpy 合成） |

### 风格块（`brief.json` 的 `style`，全片逐字复用）

```
Stylised 2.5D cartoon animation. Character designed like 2D anime: clean uniform outlines, exaggerated cute chibi proportions, big expressive eyes - rendered with 3D lighting and materials: glossy specular highlights, soft 3D shadows, high saturation, bright punchy colours. Looks like 2D anime but lit like 3D. Family-friendly children's animation, cinematic 16:9 frame, no text, no subtitles, no watermark. Warm golden afternoon sunlight over a farmyard, soft volumetric sunbeams with floating dust motes, gentle rim light on the feathers.
```

### 角色块（`brief.json` 的 `character`，全片逐字复用）

```
Penny, a plump mother hen: brown-and-white speckled feathers, a bright red comb and a small red wattle, a short pointed orange beak, round dark eyes, a small fanned tail, and two orange legs each with three toes. No collar, no accessories.
```

### 分镜护栏（脚本自动附加）

```
EXACTLY ONE character in the entire frame. No second copy of the character, no other animals, no humans.
```

---

## 七、待办

- [x] 剧本 v2（本文件，21 镜 / 57.0s）
- [x] `brief.json`（机器交接契约）
- [ ] **矛盾 2 / 7 决策** → 是否接受"公鸡句只由字幕承载"
- [ ] 角色三视图 + 九宫格表情图 → 用户确认（检查点 C4 / C5）
- [ ] 单角色参考图 `character/penny_ref.png`
- [ ] 21 张分镜图（首帧）+ 分镜板 → 用户确认（C6）
- [ ] 21 段视频片段（单首帧锚定）
- [ ] 双语字幕渲染 + BGM
- [ ] 配音方案（候选试听 → C7）
- [ ] 成片合成与验收（C8）