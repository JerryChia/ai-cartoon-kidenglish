# 《小火烈鸟菲菲》分镜脚本 · v2（连贯性修订版）

> 依 `skills/kids-english-video`（G1：剧本审查 + 连贯性检测）重写，替换 `pages/page006/script.md`（旧 18 镜草稿，保留不删）
> 原型：`pages/page006/page006.png`「06 关于火烈鸟可以教的英语」（12 句）
> 主角：**火烈鸟 Fifi**（单独出场）｜风格：**C · 2D+3D 混合**｜生视频：内网 `h3-ref2v`
> 总时长：**57.0 秒 / 21 镜**（每镜 2.2–3.4s，均值 2.71s）｜上限 60s

---

## 一、审查与矛盾清单（需你决策）

| # | 类型 | 问题 | 处理 / 代价 |
|:--:|:--:|:---|:---|
| 1 | **阻断（已处理）** | 旧稿 S16–S18「听到叫声 → 一只白色小火烈鸟走过来 → 大小火烈鸟并肩看夕阳」出现**第二个角色**；护栏 `EXACTLY ONE character ... no other animals` 会把它复制成两只火烈鸟 | 按 §5.1 **删除该桥段**，改为**同一角色的温情收束**：S20 夕阳下缓慢舒展双翼、S21 单腿立在夕阳水面 + 镜头拉远。**代价**：失去「雏鸟 = 火烈鸟宝宝」桥段（海报无此句，覆盖率不受影响） |
| 2 | **阻断（已处理）** | 旧稿 S01「湖面上，**一群**粉色影子」本身就写了多只角色 | 改为**单只角色的剪影**（S01 只有 Fifi 一只，远处沙洲与巢丘以道具出现） |
| 3 | **阻断（已处理）** | 海报第 7 句 `The flamingo has one curved bill, one long neck, two wings, pink feathers, two long legs and two webbed feet.` 共 6 个部位、19 词，单镜约需 6s+，动作严重过载 | **拆成 S06–S11 六镜**，逐镜一个部位（与 page002 拆 5 镜同一做法，S06–S11 的 `sub_en` 首尾相接后与海报原句**逐字相同**）。**代价**：+5 镜 |
| 4 | **阻断（已处理）** | `They live together in big groups.` 语义要求**一群火烈鸟**，与单角色护栏直接冲突 | 主角只有一只；改用**道具**暗示群体：S13 画面里是沙洲上**一整排空的泥巢丘**（mud nest mounds）+ 湿沙上**密集的三趾脚印**，Fifi 转头望向那排巢丘。**代价**：看不到同伴，「成群」只能靠道具 + 字幕表达 |
| 5 | **阻断（已处理）** | `They love to eat snails, plants, fish and shrimps.` 里的蜗牛 / 鱼 / 虾都是动物，属 `no other animals` 禁止范围 | 食物**一律留在画外 / 不可辨**：S17 只有水下的**泥沙雾、水草茎与两枚空螺壳**（道具），`scene` 明确写死 `No fish, no shrimps, no other animal anywhere in the frame`。**代价**：看不到猎物，靠低头滤食动作 + 字幕理解 |
| 6 | **需确认** | 旧稿自创台词 10 句（`The flamingo has beautiful pink feathers.` / `It lives near the water.` / `It has a long neck.` / `and a long beak.` / `and two long legs.` / `It uses its wings to fly.` / `It stands on one leg to rest.` / `Flamingos eat shrimp and algae.` / `They get their pink color from their food.` / `A baby flamingo is called a chick.`）与海报原句不符或海报没有；同时海报 8 句被旧稿漏掉 | 自创台词**全部删除**；漏掉的 8 句（`They live near shallow water.` / `They can swim and fly.` / `They like lakes, ponds and oceans.` / `It is a big bird.` / `Flamingos are pink and tall.` / `They live together in big groups.` / `They stand on two legs to eat.` / `They love to eat snails, plants, fish and shrimps.`）**全部补回**，最终 12/12 全覆盖 |
| 7 | 已处理 | 旧稿把 5 镜（S11–S15）写成无字幕动作镜，导致海报仍有 8 句没有落点 | 本版把无字幕镜压到 **4 个**（S18–S21，收束段），前 17 镜全部承载海报台词 |
| 8 | 已处理 | 旧稿风格是「2D 吉卜力手绘动画」，与本批统一风格块不一致 | 全片改用统一风格块（见第六节），材质词用 `feathers` |
| 9 | 已处理 | 旧稿 18 镜每镜固定 3.0s，无逐镜时间码；且 S04「转一圈展示羽毛」这类 360° 转身动作 AI 视频模型做不稳 | 重排为 **21 镜 / 57.0s**，逐镜时间码；删掉「原地转一圈」，改为侧视 + 镜头横摇 / 展翅等可执行动作 |
| 10 | 说明 | 海报 `raw_text` 用的是弯引号 `let’s`，本版统一写作直引号 `let's`（与黄金参考 page002 一致） | 不改语义，仅统一字符 |

---

## 二、屏幕方向锁定（全片不可翻转）

```
【浅湖】  开阔水面 / 远处沙洲与巢丘群 / 落日 ← 左 ····· 画面 ····· 右 → 近岸浅滩 / 芦苇丛 / 沙地
```

- **全片主轴**：Fifi 朝**左**（面向开阔水面与落日）；S14 踩水起飞也是**由右向左**，与主轴一致
- **S13（唯一例外镜）**：身体仍朝**左**，只有**头部**先转向左（看那排巢丘）、再转向右（看一眼近岸芦苇）、最后转回左 —— 用「转头」明确交代，不算身体反向
- 其余各镜（含 S15 单腿休息、S16 双腿进食、S19 浅水行走）身体一律朝左

> 画面里**不出现人类，也不出现第二只动物**；「同伴 / 家」的语义用道具暗示（巢丘、脚印、芦苇、沙洲）。

---

## 三、分镜表（21 镜 / 57.0s）

> 每镜含 **主体 / 动作 / 镜头 / 衔接** 四要素。单镜连续动作 ≤ 3 个。

### 第一幕 · 浅湖开场｜5 镜 · 13.8s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接（上一镜末帧 → 本镜首帧） | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S01 | 0:00.0–0:03.4 | 3.4 | 浅湖全景 + 远处孤影 | 单腿静立不动 → 头缓缓再转向左 → 水面涟漪、日影轻颤 | 大远景，低机位，缓慢推近 | —（开场） | **Today, let's talk about the flamingo.**<br>今天，让我们聊一聊火烈鸟。 |
| S02 | 0:03.4–0:06.2 | 2.8 | 头 / 长颈 | 头从肩羽里抬起 → 长颈绕向镜头 → 眨眼 → 颈松成 S 形停住 | 中景，平视，跟随头部 | S01 尾「头转向左」→ 本镜首「头刚从肩羽里抬起」 | **This is a flamingo.**<br>这是一只火烈鸟。 |
| S03 | 0:06.2–0:08.6 | 2.4 | 全身（颈） | 长颈笔直上伸到最高 → 停住 → 头微低 → 朝左下方看 | 低机位仰拍，竖构图 | S02 尾「颈松成 S」→ 本镜首「颈刚开始上伸」 | **It is a big bird.**<br>它是一只很大的鸟。 |
| S04 | 0:08.6–0:11.2 | 2.6 | 腿 / 水线 | 静立 → 重心换腿 → 抬一只脚、水面起涟漪 → 放回、停住 | 中景，侧视，水线机位 | S03 尾「头朝左下看」→ 本镜首「腿已在水里、刚开始换重心」 | **They live near shallow water.**<br>它们生活在浅水区附近。 |
| S05 | 0:11.2–0:13.8 | 2.6 | 全身 + 三层水景 | 静立不动 → 头从右侧池塘缓慢转向左侧远海地平线 → 定住远望 | 大远景，高机位，缓慢横摇（右 → 左） | S04 尾「脚放回停住」→ 本镜首「头刚开始转」 | **They like lakes, ponds and oceans.**<br>它们喜欢湖泊、池塘和海洋。 |

### 第二幕 · 认识身体（海报第 7 句拆 6 镜）｜6 镜 · 14.0s

| # | 时间码 | 时长 | 主体 | 动作 | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S06 | 0:13.8–0:16.2 | 2.4 | 弯喙 | 喙微张 → 深色舌尖露一下 → 喙合上 → 喙尖下沉定住 | 微距特写，侧脸 | S05 尾「头定住远望」→ 本镜首「喙刚张开」 | **The flamingo has one curved bill,**<br>火烈鸟有一个弯曲的喙， |
| S07 | 0:16.2–0:18.4 | 2.2 | 长颈 | 长颈缓慢向上展开 → 伸直到位 → 向前下方弯成更深的 S 形 | 中近景，侧视 | S06 尾「喙合上、喙尖下沉」→ 本镜首「颈刚开始上展」 | **one long neck,**<br>一个长脖子， |
| S08 | 0:18.4–0:20.8 | 2.4 | 双翼 | 双翼抬起 → 半展、深粉飞羽张开 → 慢扇两下 → 收拢贴回身体 | 中景，侧后方 | S07 尾「颈弯成 S」→ 本镜首「双翼刚开始抬」 | **two wings,**<br>两个翅膀， |
| S09 | 0:20.8–0:23.0 | 2.2 | 羽毛 | 体侧羽毛蓬起、羽支分开 → 粉色光泽在表面流动 → 羽毛伏平恢复光滑 | 微距特写，侧后方 | S08 尾「翼收拢贴回」→ 本镜首「羽毛刚开始蓬起」 | **pink feathers,**<br>粉色的羽毛， |
| S10 | 0:23.0–0:25.2 | 2.2 | 两条长腿 | 重心从一条腿换到另一条 → 抬腿出水 → 再落回水里、涟漪散开 → 站定 | 低机位侧视，水线机位 | S09 尾「羽毛伏平」→ 本镜首「重心刚开始换」 | **two long legs**<br>两条长腿 |
| S11 | 0:25.2–0:27.8 | 2.6 | 带蹼的脚（水下） | 蹼趾张到最宽 → 下压入沙、扬起一小团沙 → 另一只脚换位、蹼再次张开 | 水下微距 | S10 尾「站定」→ 本镜首「蹼趾刚开始张开」 | **and two webbed feet.**<br>和两个有蹼的脚。 |

### 第三幕 · 粉色的大个子与同伴｜2 镜 · 5.4s

| # | 时间码 | 时长 | 主体 | 动作 | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S12 | 0:27.8–0:30.2 | 2.4 | 全身 + 芦苇 | 挺直站高 → 长颈笔直上伸、头明显高过芦苇 → 微低头放松、站姿不变 | 中远景，侧视，竖构图 | S11 尾「蹼趾再次张开」→ 本镜首「身体刚开始挺直」 | **Flamingos are pink and tall.**<br>火烈鸟是粉色的而且很高。 |
| S13 | 0:30.2–0:33.2 | 3.0 | 全身 + 巢丘群 | 头转向左看那排巢丘 → 头转向右看近岸芦苇 → 头转回左定住（身体始终朝左） | 大远景，平视 | S12 尾「微低头放松」→ 本镜首「头刚开始左转」 | **They live together in big groups.**<br>它们成群结队地生活在一起。 |

### 第四幕 · 泳与飞、两种站姿｜3 镜 · 8.2s

| # | 时间码 | 时长 | 主体 | 动作 | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S14 | 0:33.2–0:36.0 | 2.8 | 全身 | 双翼用力下拍 → 蹼足踩水由右向左奔跑、溅起水花 → 离水升空 → 平飞、长腿后拖 | 侧面同速跟拍，水线机位 | S13 尾「头转回左定住」→ 本镜首「双翼刚抬起、脚刚触水」 | **They can swim and fly.**<br>它们会游泳和飞翔。 |
| S15 | 0:36.0–0:38.6 | 2.6 | 全身（单腿） | 头低下埋进肩羽 → 一条长腿折起收进腹羽 → 眼半闭 → 单腿静止、身体轻晃呼吸 | 中景，侧视 | S14 尾「平飞长腿后拖」→ 本镜首「已落回水面、头刚开始低」 | **They stand on one leg to rest.**<br>它们单腿站立休息。 |
| S16 | 0:38.6–0:41.4 | 2.8 | 全身（双腿） | 从单腿姿势站直、两腿分开踏稳 → 长颈折下、头倒插入水 → 水面起圈圈涟漪、保持 | 中景，侧视，水线机位 | S15 尾「单腿静止」→ 本镜首「刚开始伸直双腿」 | **They stand on two legs to eat.**<br>它们用两条腿站立进食。 |

### 第五幕 · 进食（食物留在画外）｜3 镜 · 9.0s

| # | 时间码 | 时长 | 主体 | 动作 | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S17 | 0:41.4–0:44.4 | 3.0 | 头 / 喙（水下） | 喙在淤泥里左右大幅扫动 → 搅起一团泥沙、喙开合滤食 → 头微抬、长颈开始回升 | 侧面特写，水线机位 | S16 尾「头倒插入水、保持」→ 本镜首「喙刚开始左右扫」 | **They love to eat snails, plants, fish and shrimps.**<br>它们喜欢吃蜗牛、植物、鱼和虾。 |
| S18 | 0:44.4–0:47.4 | 3.0 | 头 / 长颈 | 头抬出水面 → 喉部滚动咽两下 → 甩掉喙尖水珠 → 长颈盘回松弛 S 形、停住 | 中近景，侧视 | S17 尾「头微抬、颈开始回升」→ 本镜首「头刚出水面」 | *（无字幕 · 水滴声与满足的轻哼）* |
| S19 | 0:47.4–0:50.4 | 3.0 | 全身 + 水面 | 长腿高抬走出两步（朝左）→ 水面拖出 V 形尾迹 → 放慢 → 停下 | 侧面平移跟拍，水线机位 | S18 尾「颈盘回 S 停住」→ 本镜首「一条腿刚抬起离水」 | *（无字幕 · 涉水声）* |

### 第六幕 · 收束｜2 镜 · 6.6s

| # | 时间码 | 时长 | 主体 | 动作 | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S20 | 0:50.4–0:53.8 | 3.4 | 全身 + 双翼 | 双翼缓缓抬起 → 展到最宽、夕阳透过飞羽 → 保持一下 → 收拢贴回身体、静止 | 中景，缓慢推近 | S19 尾「停下、腿刚落地」→ 本镜首「双翼刚开始抬」 | *（无字幕 · 风声与远处水鸟环境音，画面内无第二只动物）* |
| S21 | 0:53.8–0:57.0 | 3.2 | 全身 + 浅湖 | 折起一条长腿 → 头埋回肩羽 → 单腿静止、缓慢呼吸 → 镜头缓慢拉远露出整个黄昏浅湖 | 缓慢拉远，大远景，低机位 | S20 尾「翼收拢静止」→ 本镜首「刚折腿、头将埋」 | *（无字幕 · 安静收尾）* |

**合计：57.0 秒 / 21 镜**

---

## 四、知识点覆盖核对（海报全部台词）

| 海报台词 | 落点 |
|:---|:---:|
| Today, let's talk about the flamingo. | S01 ✅ |
| This is a flamingo. | S02 ✅ |
| It is a big bird. | S03 ✅ |
| They live near shallow water. | S04 ✅ |
| They like lakes, ponds and oceans. | S05 ✅ |
| The flamingo has one curved bill, | S06 ✅ |
| one long neck, | S07 ✅ |
| two wings, | S08 ✅ |
| pink feathers, | S09 ✅ |
| two long legs | S10 ✅ |
| and two webbed feet. | S11 ✅ |
| Flamingos are pink and tall. | S12 ✅ |
| They live together in big groups. | S13 ✅ |
| They can swim and fly. | S14 ✅ |
| They stand on one leg to rest. | S15 ✅ |
| They stand on two legs to eat. | S16 ✅ |
| They love to eat snails, plants, fish and shrimps. | S17 ✅ |

> S06–S11 六段首尾相接后与海报第 7 句**逐字相同**（已脚本核验：`True`）。

**12/12 全覆盖，17 条字幕**（无补充句）；无字幕镜 **4 个**（S18 / S19 / S20 / S21）。

---

## 五、情绪曲线

```
梦幻(落日孤影) → 高贵(自我介绍) → 挺拔(仰拍显高) → 安静(浅水没腿)
  → 开阔(湖·塘·海) → 精致(弯喙) → 优雅(长颈) → 灵动(展翼)
  → 柔美(羽毛) → 纤细(长腿) → 好奇(蹼足) → 骄傲(高过芦苇)
  → 归属(望向巢丘群) → 自由(踩水起飞) → 安宁(单腿休息) → 专注(双腿进食)
  → 认真(水中滤食) → 满足(抬头吞咽) → 从容(浅水行走)
  → 舒展(夕阳展翼) → 治愈(单腿立影，拉远)
```

---

## 六、生成参数

| 项 | 值 |
|:---|:---|
| 风格 | **C · 2D+3D 混合**（动漫造型 + 描边 + 3D 打光材质） |
| 角色基准图 | `pages/page006/character/ref.png`（**单角色参考图**：一只、全身、平背景） |
| 生图模型 | 内网 `qwen-image-2.1`，16:9，standard 档 |
| 生视频模型 | 内网 `h3-ref2v`，**单首帧 + 运动描述**（不用双图锚定） |
| 片段规格 | 1344×768 / 24fps，每镜按上表时长（请求取整秒，后期裁到目标时长） |
| 成片规格 | 1344×768 / 24fps / 57.0s / H.264 |
| 字幕 | 白粗体 + 黑描边，英文在上、中文在下 |
| 配音 | 童声（复用 page001 方案：F5-TTS 克隆；音色需你确认） |
| 配乐 | 竖琴 / 弦乐风格舒缓 BGM（numpy 合成） |

### 风格块（全片逐字复用）

```
Stylised 2.5D cartoon animation. Character designed like 2D anime: clean uniform outlines,
exaggerated cute chibi proportions, big expressive eyes - rendered with 3D lighting and
materials: glossy specular highlights, soft 3D shadows, high saturation, bright punchy colours.
Looks like 2D anime but lit like 3D. Family-friendly children's animation, cinematic 16:9 frame,
no text, no subtitles, no watermark. Warm golden sunset light over the shallow lagoon, soft
volumetric sunbeams, gentle rim light on the feathers.
```

### 角色块（全片逐字复用）

```
Fifi, a graceful flamingo: soft pink-to-coral gradient feathers, a very long S-curved neck,
a curved black-tipped beak, big round dark eyes, long elegant wing feathers, and two very long
thin pink legs with webbed feet. No collar, no accessories.
```

### 唯一性护栏（脚本自动追加）

```
EXACTLY ONE character in the entire frame. No second copy of the character, no other animals, no humans.
```

---

## 七、待办

- [x] 剧本 v2（本文件，21 镜 / 57.0s）
- [x] `brief.json`（21 镜 / 57.0s，已通过 §7 自检）
- [ ] 矛盾 1 / 4 / 5 处理方式复核（单角色收束、成群靠巢丘道具、食物留画外）
- [ ] 角色定妆（G2）：三视图 + 九宫格表情图 + `character/ref.png`
- [ ] 分镜图（G3）：21 张首帧 + 分镜板 → **批量模式唯一必停检查点 C6**
- [ ] 视频片段（G4，另一个会话执行）：21 段，单首帧锚定
- [ ] 字幕 / 配音 / 配乐 / 合成（G5）