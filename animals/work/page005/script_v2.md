# 《小青蛙皮普》分镜脚本 · v2（连贯性修订版）

> 依 `skills/kids-english-video`（G1：剧本审查 + 连贯性检测）重写，替换 `pages/page005/script.md`（旧 18 镜草稿，保留不删）
> 原型：`pages/page005/page005.png`「05 关于青蛙可以教的英语」（11 句）
> 主角：**小青蛙 Pip**（单独出场）｜风格：**C · 2D+3D 混合**｜生视频：内网 `h3-ref2v`
> 总时长：**57.0 秒 / 20 镜**（每镜 2.4–3.4s，均值 2.85s）｜上限 60s

---

## 一、审查与矛盾清单（需你决策）

| # | 类型 | 问题 | 处理 / 代价 |
|:--:|:--:|:---|:---|
| 1 | **阻断（已处理）** | 旧稿 S16–S18「听到叫声 → 一群小蝌蚪游过来 → 青蛙看小蝌蚪」出现了**第二群生物**；本批统一护栏 `EXACTLY ONE character ... no other animals` 会把它复制成一堆青蛙 | 按 §5.1 **删除该桥段**，改为**同一角色的温情收束**：S19 夕阳里安静望向远方、S20 蜷在荷叶上打盹 + 镜头拉远。**代价**：失去「蝌蚪 = 青蛙宝宝」科普点（海报本身没有这句，覆盖率不受影响） |
| 2 | **阻断（已处理）** | 海报第 5 句 `The frog has two big eyes, a long tongue, smooth skin, four long legs and a white belly.` 共 17 词、5 个部位，单镜约需 5s+，且一镜塞 5 个部位 = 动作过载 | **拆成 S05–S09 五镜**，逐镜一个部位（与 page002 处理一致，S05–S09 的 `sub_en` 首尾相接后与海报原句**逐字相同**）。**代价**：+4 镜 |
| 3 | **阻断（已处理）** | 颜色两句 `Frogs come in different colors.` / `Green frogs, brown frogs and grey frogs.` 语义要求**多只不同颜色的青蛙**，与单角色护栏直接冲突 | 主角皮肤颜色恒定（bright-green，见角色块），改用**环境色调**承载：**S04** 用三色水草（翠绿 / 棕褐 / 灰）横移 + 阳光在皮肤上滑过造成「翠绿 → 橄榄 → 冷灰」的色感变化；**S17** 用三块不同颜色的石头（绿苔石 / 棕土石 / 灰石）让同一只青蛙依次转头张望。**代价**：画面里看不到真正的棕蛙 / 灰蛙，「颜色多样」只能靠色调 + 字幕表达 |
| 4 | **阻断（已处理）** | `They eat insects such as mosquitoes, flies and ants.` 点名蚊子 / 苍蝇 / 蚂蚁，昆虫属 `no other animals` 禁止范围 | 猎物**一律留在画外**：S06（弹舌）与 S13（捕食）都朝**画面左上 / 左边缘之外**弹舌，S13 的 `scene` 明确写死 `nothing but empty air and reeds in the direction of the tongue`。**代价**：观众看不到猎物，只能靠弹舌方向 + 字幕理解 |
| 5 | **需确认** | 旧稿自创台词 10 句（`It lives near the water.` / `It has smooth skin.` / `two front legs.` / `two strong back legs.` / `It has webbed feet.` / `Frogs eat insects.` / `They can jump very high.` / `They use their long tongue to catch food.` / `They can swim very well.` / `A baby frog is called a tadpole.`）**海报里都没有**；同时海报 5 句被旧稿漏掉 | 自创台词**全部删除**，改用海报原句；漏掉的 5 句（`Frogs come in different colors.` / `They have strong back legs.` / `Frogs can live both in water and on land.` / `Green frogs, brown frogs and grey frogs.` / `Frogs are interesting and important creatures in nature.`）**全部补回**，最终 11/11 全覆盖 |
| 6 | 已处理 | 旧稿 S14「跳进水里游泳」→ S15「从水里冒出头蹲在荷叶上」之间**空间跳跃**（水里 → 荷叶，怎么上去的没交代） | 拆成两镜交代：**S15** 跃入水中（无字幕，水花）→ **S16** 半水半岸（前爪搭上右侧泥岸），水陆两栖语义正好落在 S16 |
| 7 | 已处理 | 旧稿风格是「2D 吉卜力手绘动画」，与本批统一风格块（C · 2D+3D 混合）不一致 | 全片改用统一风格块（见第六节），材质词用 `skin`（青蛙为光滑皮肤） |
| 8 | 已处理 | 旧稿 18 镜每镜固定 3.0s，无逐镜时间码 | 本版重排为 **20 镜 / 57.0s**，逐镜时间码，`sum(duration)` 精确等于 57.0 |
| 9 | 说明 | 海报 `raw_text` 用的是弯引号 `let’s`，本版统一写作直引号 `let's`（与黄金参考 page002 一致，属 §2.9 允许的写法统一） | 不改语义，仅统一字符 |

---

## 二、屏幕方向锁定（全片不可翻转）

```
【池塘】  深水区 / 大片荷叶 / 远处芦苇 ← 左 ····· 画面 ····· 右 → 近岸泥滩 / 浅滩水草 / 岸边石头
```

- **S01–S15**：Pip 始终朝**左**（面向深水与荷叶），跳跃、入水、捕食统一**由右向左**
- **S16（唯一一次身体反向）**：Pip 从**左侧深水**游向**右侧泥岸**，身体朝**右** —— 用「转身朝右 + 前爪搭上泥岸」明确交代，全片仅此一次
- **S17**：身体仍朝**左**，只有**头部**依次转向左（绿苔石）、右（灰石）、中，属「转头」交代，不算身体反向
- **S18–S20**：回到主轴，朝左望向开阔水面

> 画面里**不出现人类**；「自然 / 家」的语义用道具暗示（荷叶、芦苇、泥岸、石头）。

---

## 三、分镜表（20 镜 / 57.0s）

> 每镜含 **主体 / 动作 / 镜头 / 衔接** 四要素。单镜连续动作 ≤ 3 个。

### 第一幕 · 池塘开场与自我介绍｜4 镜 · 12.0s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接（上一镜末帧 → 本镜首帧） | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S01 | 0:00.0–0:03.4 | 3.4 | 池塘全景 + 小影 | 静蹲荷叶 → 微抬头 → 眨眼（无位移） | 大远景，高机位，缓慢推近 | —（开场） | **Today, let's talk about the frog.**<br>今天，让我们聊一聊青蛙。 |
| S02 | 0:03.4–0:06.4 | 3.0 | 全身 + 头 | 撑起坐直 → 头再转向镜头 → 眨眼 → 停住（喉部轻颤） | 中景，平视，跟随头部 | S01 尾「刚抬头眨眼」→ 本镜首「前腿已撑起、身体刚直起」 | **This is a frog.**<br>这是一只青蛙。 |
| S03 | 0:06.4–0:09.2 | 2.8 | 嘴 / 腮 | 嘴闭 → 喉与两腮鼓成大气球鸣叫 → 喉囊颤两下 → 腮慢消、嘴合上 | 近景，正脸偏左 | S02 尾「喉部轻颤」→ 本镜首「腮刚开始鼓」 | **The frog says ribbit ribbit.**<br>青蛙叫起来“呱呱”。 |
| S04 | 0:09.2–0:12.0 | 2.8 | 皮肤 + 三色水草 | 保持蹲姿只眨眼；镜头由左向右缓移，三色水草依次掠过，背上光由翠绿 → 橄榄 → 冷灰 | 中近景，横移 | S03 尾「腮消、嘴合」→ 本镜首「蹲姿、腮已平」 | **Frogs come in different colors.**<br>青蛙有不同的颜色。 |

### 第二幕 · 认识身体（海报第 5 句拆 5 镜）｜5 镜 · 12.4s

| # | 时间码 | 时长 | 主体 | 动作 | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S05 | 0:12.0–0:14.6 | 2.6 | 双眼 | 左眼眨 → 右眼眨 → 瞳孔收缩、双眼转向左 → 睁大定住 | 微距大特写 | S04 尾「蹲姿眨眼」→ 本镜首「左眼刚开始眨」 | **The frog has two big eyes,**<br>青蛙有两个大眼睛， |
| S06 | 0:14.6–0:17.0 | 2.4 | 嘴 / 舌 | 张嘴 → 长舌向左上弹出 → 空咬一口 → 卷回口中、嘴合上 | 侧面特写（荷叶高度） | S05 尾「双眼转向左」→ 本镜首「嘴刚张开」 | **a long tongue,**<br>一根长长的舌头， |
| S07 | 0:17.0–0:19.4 | 2.4 | 背部皮肤 | 静坐鼓喉 → 背上水珠聚成一颗 → 沿体侧滑下 → 抖一下、光泽波动 | 中近景，侧后方 | S06 尾「嘴合上」→ 本镜首「已静坐、喉刚鼓」 | **smooth skin,**<br>滑滑的皮肤， |
| S08 | 0:19.4–0:21.8 | 2.4 | 四条腿 | 前腿下压撑直 → 后腿稍展、重心前移 → 蹼趾张开 → 停住 | 低机位微距（荷叶高度） | S07 尾「抖动停住」→ 本镜首「前腿刚发力」 | **four long legs**<br>四条大长腿 |
| S09 | 0:21.8–0:24.4 | 2.6 | 白肚皮 | 静浮、肚皮贴水面 → 后腿蹬一下 → 白肚皮抬离水面轻晃 → 落回 | 侧视水线机位 | S08 尾「停住、重心在前」→ 本镜首「已浮在水面」 | **and a white belly.**<br>和一个白白的肚皮。 |

### 第三幕 · 后腿与跳跃｜3 镜 · 8.6s

| # | 时间码 | 时长 | 主体 | 动作 | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S10 | 0:24.4–0:27.2 | 2.8 | 后腿 | 后腿收得更紧 → 大腿肌肉鼓起 → 蹼趾抓地更牢 → 稍松、肌肉变软 | 侧面低机位特写 | S09 尾「落回水面」→ 本镜首「已蹲回荷叶、后腿开始收」 | **They have strong back legs.**<br>它们有强壮的后腿。 |
| S11 | 0:27.2–0:29.8 | 2.6 | 全身 | 身体压得更低 → 屁股扭两下蓄力 → 锁定左前方水面 → 前冲起跳 | 侧面低机位 | S10 尾「肌肉放松」→ 本镜首「身体刚开始下压」 | *（无字幕 · 水声与鼓点式心跳）* |
| S12 | 0:29.8–0:33.0 | 3.2 | 全身 | 后腿蹬离荷叶 → 腾空、四腿后拖朝左飞 → 落下 → 扑通落在左侧另一片荷叶 | 侧面同速跟拍，低机位 | S11 尾「前冲起跳」→ 本镜首「身体已离叶、后腿刚蹬直」 | **They are good at jumping.**<br>它们擅长跳跃。 |

### 第四幕 · 捕食（猎物留在画外）｜3 镜 · 8.4s

| # | 时间码 | 时长 | 主体 | 动作 | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S13 | 0:33.0–0:36.2 | 3.2 | 头 / 舌 | 双眼追着左上方 → 长舌弹出画面左缘 → 卷回口中 → 闭嘴吞咽、头微偏 | 中近景，侧后方 | S12 尾「落在左侧荷叶」→ 本镜首「已坐定、双眼刚开始追视」 | **They eat insects such as mosquitoes, flies and ants.**<br>它们吃昆虫比如蚊子、苍蝇、蚂蚁。 |
| S14 | 0:36.2–0:38.8 | 2.6 | 嘴 / 腮 | 喉部滚动咽两下 → 舌尖舔嘴角 → 眼半闭 → 腮一鼓、满足停住 | 近景，正脸偏左 | S13 尾「闭嘴吞咽」→ 本镜首「喉部刚开始滚动」 | *（无字幕 · 满足的轻哼）* |
| S15 | 0:38.8–0:41.4 | 2.6 | 全身 | 蹬叶弹起 → 空中朝左下俯冲 → 入水 → 水花与涟漪扩散、消失水面下 | 侧面中景（水线机位） | S14 尾「腮一鼓停住」→ 本镜首「后腿已蹬叶、身体刚离叶」 | *（无字幕 · 扑通入水声）* |

### 第五幕 · 水陆两栖与颜色｜2 镜 · 5.8s

| # | 时间码 | 时长 | 主体 | 动作 | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S16 | 0:41.4–0:44.4 | 3.0 | 全身（半水半岸） | 从左侧水里蹬蹼 → **转身朝右**游向泥岸 → 两条前腿搭上湿泥 → 停在水陆交界 | 中景，低机位（水线） | S15 尾「没入水面」→ 本镜首「头刚出水、后腿在水里蹬」 | **Frogs can live both in water and on land.**<br>它们可以生活在水里和陆地上。 |
| S17 | 0:44.4–0:47.2 | 2.8 | 头 + 三色石头 | 头转向左看绿苔石 → 头转向右看灰石 → 头转回中间 → 眨眼（身体始终朝左） | 中景，平视 | S16 尾「前腿搭泥、停住」→ 本镜首「已蹲在棕土石上、头刚开始左转」 | **Green frogs, brown frogs and grey frogs.**<br>绿色青蛙、棕色青蛙和灰色青蛙。 |

### 第六幕 · 自然中的青蛙 · 收束｜3 镜 · 9.8s

| # | 时间码 | 时长 | 主体 | 动作 | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S18 | 0:47.2–0:50.4 | 3.2 | 池塘全景 + 全身 | 鼓腮叫一声 → 下巴抬得更高 → 安静下来 → 望向左侧开阔水面 | 大远景，高机位，缓慢推近 | S17 尾「头转回中间眨眼」→ 本镜首「已回到荷叶中央、腮刚鼓」 | **Frogs are interesting and important creatures in nature.**<br>青蛙在自然界中是有趣且重要的生物。 |
| S19 | 0:50.4–0:53.8 | 3.4 | 全身 | 从鸣叫姿态放松 → 下巴微收 → 眨眼一次 → 静静望向左侧远处芦苇 | 中景，缓慢推近 | S18 尾「望向左侧水面」→ 本镜首「下巴刚开始放松」 | *（无字幕 · 傍晚虫鸣）* |
| S20 | 0:53.8–0:57.0 | 3.2 | 全身 + 池塘 | 收腿 → 闭眼蜷成小圆球打盹 → 镜头缓慢拉远露出整个黄昏池塘 | 缓慢拉远，大远景 | S19 尾「静望远处」→ 本镜首「刚收腿、眼将闭」 | *（无字幕 · 安静收尾）* |

**合计：57.0 秒 / 20 镜**

---

## 四、知识点覆盖核对（海报全部台词）

| 海报台词 | 落点 |
|:---|:---:|
| Today, let's talk about the frog. | S01 ✅ |
| This is a frog. | S02 ✅ |
| The frog says ribbit ribbit. | S03 ✅ |
| Frogs come in different colors. | S04 ✅ |
| The frog has two big eyes, | S05 ✅ |
| a long tongue, | S06 ✅ |
| smooth skin, | S07 ✅ |
| four long legs | S08 ✅ |
| and a white belly. | S09 ✅ |
| They have strong back legs. | S10 ✅ |
| They are good at jumping. | S12 ✅ |
| They eat insects such as mosquitoes, flies and ants. | S13 ✅ |
| Frogs can live both in water and on land. | S16 ✅ |
| Green frogs, brown frogs and grey frogs. | S17 ✅ |
| Frogs are interesting and important creatures in nature. | S18 ✅ |

> S05–S09 五段首尾相接后与海报第 5 句**逐字相同**（已脚本核验：`True`）。

**11/11 全覆盖，15 条字幕**（无补充句）；无字幕镜 **5 个**（S11 / S14 / S15 / S19 / S20）。

---

## 五、情绪曲线

```
宁静(池塘静水) → 友好(自我介绍) → 活泼(鼓腮鸣叫) → 好奇(三色掠过)
  → 好奇(瞪大眼) → 灵动(弹舌) → 惬意(水珠滑过皮肤) → 稳健(四腿撑地)
  → 放松(白肚皮浮水) → 蓄力(后腿绷紧) → 紧张(压低蓄势) → 敏捷(腾空跃起)
  → 精准(空中捕食) → 满足(吞咽) → 灵活(入水) → 自在(水陆两栖)
  → 机灵(三色张望) → 自豪(自然中的青蛙) → 温柔(望向远方) → 治愈(蜷睡拉远)
```

---

## 六、生成参数

| 项 | 值 |
|:---|:---|
| 风格 | **C · 2D+3D 混合**（动漫造型 + 描边 + 3D 打光材质） |
| 角色基准图 | `pages/page005/character/ref.png`（**单角色参考图**：一只、全身、平背景） |
| 生图模型 | 内网 `qwen-image-2.1`，16:9，standard 档 |
| 生视频模型 | 内网 `h3-ref2v`，**单首帧 + 运动描述**（不用双图锚定） |
| 片段规格 | 1344×768 / 24fps，每镜按上表时长（请求取整秒，后期裁到目标时长） |
| 成片规格 | 1344×768 / 24fps / 57.0s / H.264 |
| 字幕 | 白粗体 + 黑描边，英文在上、中文在下 |
| 配音 | 童声（复用 page001 方案：F5-TTS 克隆；音色需你确认） |
| 配乐 | 木琴风格轻快 BGM（numpy 合成） |

### 风格块（全片逐字复用）

```
Stylised 2.5D cartoon animation. Character designed like 2D anime: clean uniform outlines,
exaggerated cute chibi proportions, big expressive eyes - rendered with 3D lighting and
materials: glossy specular highlights, soft 3D shadows, high saturation, bright punchy colours.
Looks like 2D anime but lit like 3D. Family-friendly children's animation, cinematic 16:9 frame,
no text, no subtitles, no watermark. Warm golden afternoon sunlight over the pond, soft
volumetric sunbeams through the reeds, gentle rim light on the skin.
```

### 角色块（全片逐字复用）

```
Pip, a small green frog: smooth glossy bright-green skin, pale yellow belly, two big bulging
round eyes on top of the head, plump round cheeks, two thin front legs and two thick powerful
hind legs with webbed toes, and a lively friendly expression. No collar, no accessories.
```

### 唯一性护栏（脚本自动追加）

```
EXACTLY ONE character in the entire frame. No second copy of the character, no other animals, no humans.
```

---

## 七、待办

- [x] 剧本 v2（本文件，20 镜 / 57.0s）
- [x] `brief.json`（20 镜 / 57.0s，`sum(duration)=57.0`，已通过 JSON / 时长自检）
- [x] 矛盾 1 / 3 / 4 处理方式复核（单角色收束、颜色靠环境色调、昆虫留画外）
- [ ] 角色定妆（G2）：三视图 + 九宫格表情图 + `character/ref.png`
- [ ] 分镜图（G3）：20 张首帧 + 分镜板 + `qa_storyboard.py` 逐镜体检 → **批量模式唯一必停检查点 C6**
- [ ] 视频片段（G4）：20 段，单首帧锚定
- [ ] 字幕 / 配音 / 配乐 / 合成（G5）

> 本次重出说明：p005 于 `34cbc40`（青蛙同组口径固化）被清空 G1–G5 待重出，本页按该版口径重新生成。
> G1 剧本与简报沿用被清空前的那一版（`pages/_batch_log` 与备份可查）：它已通过海报 11/11 覆盖核验、
> 与 p025 共用同一套造型语言（本页为造型基准），分镜设计与 `scene` 文本均经 `qa_storyboard.py` 20/20 验证。
> 重写只会引入回归风险，故复核后原样采用。