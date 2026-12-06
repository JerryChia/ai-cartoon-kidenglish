# 《小鸵鸟的大草原》分镜脚本 · v2（连贯性修订版）

> 依 `skills/kids-english-video`（G1：剧本审查 + 连贯性检测）重写，替换 `pages/page008/script.md`（旧 18 镜草稿，保留不删）
> 原型：`pages/page008/page008.png`「08 关于鸵鸟可以教的英语」（海报 11 句英文）
> 主角：**黑白羽鸵鸟 Ozzy**（单独出场）｜风格：**C · 2D+3D 混合**｜生视频：内网 `h3-ref2v`
> 总时长：**57.0 秒 / 20 镜**（每镜 2.4–3.4s，均值 2.85s）｜上限 60s

---

## 一、审查与矛盾清单（需你决策）

| # | 类型 | 问题 | 处理 / 代价 |
|:--:|:--:|:---|:---|
| 1 | **阻断（已处理）** | 旧稿 S17/S18 的「一只小鸵鸟跑过来 → 大鸵鸟低头蹭小鸵鸟」需要第二只动物；§5.1 规定全片**只有一个角色** | **删除小鸵鸟桥段**，改为同一只鸵鸟的温情收束（S19 在夕阳里卧下 → S20 镜头拉远、整个草原安静下来）。代价：结尾没有"亲子"桥段；海报本来也没有"鸵鸟宝宝"句，故**不损失任何台词覆盖** |
| 2 | **阻断（已处理）** | 海报 `They live in groups in Africa.`（它们在非洲群居生活）要求画面出现"一群"，与单角色护栏直接冲突 | 按 §2.8 原句**保留为字幕**，画面改为 S18「一只鸵鸟独自站在开阔的非洲草原上」——"群居"信息仅由字幕承载。代价：**字幕—画面不完全对齐**，需你接受；若要严格对齐只能引入多只鸵鸟（违反 §5.1）或删句（违反 §2.8） |
| 3 | **阻断（已处理）** | 海报长句 `The ostrich has one small head, one hard beak, one long neck, two wings, soft feathers and two long legs.` 共 19 词，单镜需 6s+（超 3.4s 上限），且一镜塞 6 个部位 = 动作过载 | **拆成 S04–S09 六镜**，逐镜一个部位（与 page002 把身体长句拆 5 镜同法）。代价：+5 镜 |
| 4 | 已处理 | 旧稿台词**大量自造**，不是海报原文：`The ostrich is the biggest bird in the world.`（海报是 `largest`）、`It has a long neck.` / `and big eyes.` / `It has a flat beak.` / `It has black and white feathers.` / `It has two wings, but it cannot fly.` / `and two long strong legs.` / `They are the fastest running bird.` / `They eat leaves and seeds.` / `A baby ostrich is called a chick.` / `This is a baby ostrich; we call it chick.` 共 11 句 | 一律替换为海报原句（`The ostrich is the largest bird in the world.` / `They can run very fast.` / `They eat plants, grass, bugs and lizards.` 等），自造句全部删除 |
| 5 | **阻断（已处理）** | 旧稿 18 镜**漏掉海报的 `Ostrich eggs are large.`**（旧稿里根本没有"蛋"） | 新增 S17「干土浅坑里一颗巨大的鸵鸟蛋 + 鸵鸟低头看蛋」。代价：+1 镜 |
| 6 | 已处理 | 旧稿 S10「发现危险：远处草丛动了动 → 警觉 → 身体压低」引入了海报**没有**的"危险"动机，属于动机缺失/自造剧情 | 删除"危险"桥段，改为"起跑"：`They can run very fast.` 直接触发起跑（S11），奔跑段落由 S11–S14 连续完成 |
| 7 | 已处理 | 海报拼写使用弯引号 `can’t fly` | 统一为直引号 `can't fly`（与 page002 一致），其余逐字保留 |
| 8 | 已处理 | 旧稿「明亮日光 + 金色夕阳」两套光影混用，未写死 | 统一为**金色时刻的非洲草原阳光**（写进风格块），奔跑段落用暖逆光、收束段用低角度夕阳 |
| 9 | 已处理 | 海报页眉「08 关于鸵鸟可以教的英语」 | 是标题、不是句子 → 不落字幕 |

---

## 二、屏幕方向锁定（全片不可翻转）

```
【非洲草原】
   开阔草原 / 金合欢树 / 地平线 / 草窝与巨蛋  ← 左 ····· 画面 ····· 右 →  干枯灰灌木 + 浅色沙地（沙漠边缘）
```

- Ozzy 全片**面朝左**：朝草原深处、朝食物、朝蛋、朝夕阳；所有行走与奔跑都**向左**。
- **唯一例外镜：S02** —— 结尾 Ozzy 转头看向镜头（头转向**右后方**），在 S02 的 `motion` 里用「转头看镜头」明确交代；S03 起立即恢复朝左，此后全片不再有反向。
- 奔跑段落（S11–S14）角色与扬尘**同轴向左**，机位侧面同速跟拍，不出现左右摇摆。
- 道具位置写死：草窝 / 巨蛋 / 金合欢树恒在**左**，干枯灰灌木与沙地恒在**右**，跨镜不漂移。

---

## 三、分镜表（20 镜 / 57.0s）

> 每镜均含 **主体 / 动作（起→中→止）/ 镜头 / 衔接** 四要素；单镜连续动作不超过 3 个。

### 第一幕 · 出场（非洲草原）｜3 镜 · 8.6s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接（上一镜末帧 → 本镜首帧） | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S01 | 0:00.0–0:03.0 | 3.0 | 草原 + Ozzy 全身 | 远处静止站立 → 向左缓走三大步（长颈轻摆）→ 停步抬头 | 大远景，平视，缓慢推近 | —（开场） | **Today, let's talk about the ostrich.**<br>今天，让我们聊一聊鸵鸟。 |
| S02 | 0:03.0–0:05.6 | 2.6 | Ozzy 全身 | 双脚踩实 → 伸直长腿站到全高 → 转头看镜头（唯一例外，已交代） | 中全景，平视 | S01 尾"停步抬头" → 本镜首"双脚刚踩实" | **This is an ostrich.**<br>这是一只鸵鸟。 |
| S03 | 0:05.6–0:08.6 | 3.0 | 全身 + 金合欢树 | 长颈向上拉直、保持一瞬 → 小头微左转 → 长颈放松成弧 | 低机位仰拍 | S02 尾"转头看镜头" → 本镜首"头已转回、长颈刚开始拉直" | **The ostrich is the largest bird in the world.**<br>鸵鸟是世界上最大的鸟。 |

### 第二幕 · 认识身体（逐部位）｜6 镜 · 15.4s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S04 | 0:08.6–0:11.2 | 2.6 | 小脑袋 | 头微左转 → 长睫毛眨眼两次 → 低头再抬起 | 头部特写，平视 | S03 尾"长颈放松成弧" → 本镜首"头刚开始左转" | **The ostrich has one small head,**<br>鸵鸟有一个小脑袋、 |
| S05 | 0:11.2–0:13.6 | 2.4 | 坚硬的喙 | 张嘴 → 用力合上两下（清脆响声）→ 保持闭合 | 喙部微距 | S04 尾"低头再抬起" → 本镜首"嘴刚张开" | **one hard beak,**<br>坚硬的喙、 |
| S06 | 0:13.6–0:16.2 | 2.6 | 长脖子 | 长颈一路低到近地面 → 再扫回成高弧 → 定住 | 颈部中近景 | S05 尾"喙保持闭合" → 本镜首"长颈刚开始下低" | **one long neck,**<br>长长的脖子、 |
| S07 | 0:16.2–0:18.8 | 2.6 | 两个翅膀 | 双翅张开离开身体 → 扑腾两下（白羽一闪）→ 收回贴身 | 侧面中景 | S06 尾"长颈定住" → 本镜首"双翅刚开始张开" | **two wings,**<br>两个翅膀、 |
| S08 | 0:18.8–0:21.4 | 2.6 | 羽毛 | 全身从颈到尾抖一次（黑白羽蓬开）→ 羽毛落平 | 身体中近景 | S07 尾"双翅收回贴身" → 本镜首"肩羽刚开始耸起" | **soft feathers**<br>柔软的羽毛 |
| S09 | 0:21.4–0:24.0 | 2.6 | 两条长腿 | 抬一条长腿 → 向左迈一大步、两趾落地 → 重心前移 | 低机位近景（贴地） | S08 尾"羽毛落平" → 本镜首"一条腿刚抬起" | **and two long legs.**<br>和两条长腿。 |

### 第三幕 · 强壮的腿与奔跑｜5 镜 · 14.2s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S10 | 0:24.0–0:27.0 | 3.0 | 双腿 | 双腿用力下压 → 原地跺两下（扬起尘土）→ 稳稳站定 | 低机位侧拍（与膝同高） | S09 尾"重心已前移" → 本镜首"双腿刚开始下压" | **Their legs are very strong.**<br>它们的腿非常强壮。 |
| S11 | 0:27.0–0:29.8 | 2.8 | 全身 | 身体前倾 → 双腿用力蹬地 → 向左冲出去（长颈压低、双翅抬起） | 侧面低机位 | S10 尾"稳稳站定" → 本镜首"身体刚开始前倾" | **They can run very fast.**<br>它们能跑得非常快。 |
| S12 | 0:29.8–0:32.6 | 2.8 | 全身 | 加速到全速 → 两条长腿拉成最大跨步、双脚同时离地 → 扬尘拖在身后 | 侧面同速跟拍 | S11 尾"向左冲出" → 本镜首"身体已进入全速前冲" | *（无字幕 · 蹄声与风声）* |
| S13 | 0:32.6–0:35.4 | 2.8 | 双翅 + 全身 | 双翅完全展开如帆 → 边跑边扑两下 → 保持张开不飞起 | 侧面中景 | S12 尾"双脚离地全速" → 本镜首"双翅刚开始展开" | **They have wings, but can't fly.**<br>它们有翅膀，但不能飞。 |
| S14 | 0:35.4–0:38.2 | 2.8 | 全身 | 全速冲刺（腿与尘成模糊流线）→ 逐渐减速 → 抬头 | 全景侧面跟拍 | S13 尾"双翅保持张开" → 本镜首"已进入冲刺、尘尾刚形成" | *（无字幕 · 风声渐弱）* |

### 第四幕 · 停下觅食（草原）｜4 镜 · 12.8s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S15 | 0:38.2–0:41.6 | 3.4 | 全身 + 地貌 | 收步站定 → 长颈拉直 → 站住不动、胸口起伏两次 | 大远景，平视 | S14 尾"抬头减速" → 本镜首"双脚刚落地站定" | **They like the savanna and the desert.**<br>它们喜欢热带草原和沙漠。 |
| S16 | 0:41.6–0:45.0 | 3.4 | 喙 + 食物 | 从矮灌木上摘三片叶子 → 扯一撮草 → 一口咬住小蜥蜴、抬头闭嘴 | 贴地中近景 | S15 尾"站住不动" → 本镜首"长颈刚开始下低" | **They eat plants, grass, bugs and lizards.**<br>它们吃植物、草、虫子和蜥蜴。 |
| S17 | 0:45.0–0:48.0 | 3.0 | 头 + 巨蛋 | 小头低到巨蛋旁 → 用喙尖轻碰一下蛋 → 抬头从上往下看蛋 | 贴地中景 | S16 尾"抬头闭嘴" → 本镜首"长颈刚开始弯向蛋" | **Ostrich eggs are large.**<br>鸵鸟蛋很大。 |
| S18 | 0:48.0–0:51.0 | 3.0 | 全身 + 草原 | 站到全高 → 小头从左边地平线慢慢转到右边再转回 → 长颈抬得更高 | 大远景，平视 | S17 尾"从上往下看蛋" → 本镜首"已站到全高、头刚抬起" | **They live in groups in Africa.**<br>它们在非洲群居生活。 |

### 第五幕 · 收束（夕阳）｜2 镜 · 6.0s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S19 | 0:51.0–0:54.0 | 3.0 | 全身 | 长腿折起、身子卧到草上（长颈仍直立）→ 缓慢眨眼两次 → 安静下来 | 中远景，平视，金色时刻 | S18 尾"长颈抬得更高" → 本镜首"长腿刚开始折起" | *（无字幕 · 草叶沙沙声）* |
| S20 | 0:54.0–0:57.0 | 3.0 | 全身 + 整个草原 | 保持卧姿一动不动、缓慢呼吸；镜头缓慢拉远直到整个草原入画 | 大远景缓慢拉远 | S19 尾"安静下来" → 本镜首"卧姿已定" | *（无字幕 · 结尾画面）* |

**合计：57.0 秒 / 20 镜**

---

## 四、知识点覆盖核对（海报全部台词）

| 海报台词 | 落点 |
|:---|:---:|
| Today, let's talk about the ostrich. | S01 ✅ |
| This is an ostrich. | S02 ✅ |
| The ostrich is the largest bird in the world. | S03 ✅ |
| The ostrich has one small head, | S04 ✅ |
| one hard beak, | S05 ✅ |
| one long neck, | S06 ✅ |
| two wings, | S07 ✅ |
| soft feathers | S08 ✅ |
| and two long legs. | S09 ✅ |
| Their legs are very strong. | S10 ✅ |
| They can run very fast. | S11 ✅ |
| They have wings, but can't fly. | S13 ✅ |
| They like the savanna and the desert. | S15 ✅ |
| They eat plants, grass, bugs and lizards. | S16 ✅ |
| Ostrich eggs are large. | S17 ✅ |
| They live in groups in Africa. | S18 ✅ |
| （页眉）08 关于鸵鸟可以教的英语 | 标题、非句子 → 不落字幕 |

> 拼接自检：S04–S09 的六个片段按序拼回 = `The ostrich has one small head, one hard beak, one long neck, two wings, soft feathers and two long legs.`（与海报逐字一致）。

**11/11 全覆盖，16 条字幕，无字幕镜 4 个（S12 / S14 / S19 / S20）。**

---

## 五、情绪曲线

```
壮阔(草原开场) → 好奇(出场) → 自豪(站到全高、世界最大)
  → 有趣(逐部位展示) → 力量(跺脚) → 爆发(起跑)
  → 奔放(全速疾驰) → 幽默(张开翅膀却不飞) → 酣畅(冲刺减速)
  → 开阔(草原与沙漠) → 满足(吃植物/草/虫/蜥蜴) → 惊奇(巨大的蛋)
  → 辽阔(独自站在非洲草原) → 安宁(夕阳里卧下 + 拉远)
```

---

## 六、生成参数

| 项 | 值 |
|:---|:---|
| 风格 | **C · 2D+3D 混合**（动漫造型 + 描边 + 3D 打光材质） |
| 角色基准图 | `pages/page008/character/ozzy_ref.png`（**单角色参考图**：一只、全身、平背景；不用三视图直接作参考） |
| 生图模型 | 内网 `qwen-image-2.1`，16:9，standard 档 |
| 生视频模型 | 内网 `h3-ref2v`，**单首帧 + 运动描述**（不用双图锚定，见 `references/pitfalls.md` #5） |
| 片段规格 | 1344×768 / 24fps，每镜按分镜表时长（请求取整秒，后期裁到目标时长） |
| 成片规格 | 1344×768 / 24fps / 57.0s / H.264 |
| 字幕 | 白粗体 + 黑描边，英文在上、中文在下 |
| 配音 | 童声（复用 page001 方案：F5-TTS 克隆，流程见 `references/tts-voice.md`；音色需你确认） |
| 配乐 | 非洲鼓 + 木琴风格开阔 BGM（numpy 合成） |

### 风格块（`brief.json` 的 `style`，全片逐字复用）

```
Stylised 2.5D cartoon animation. Character designed like 2D anime: clean uniform outlines, exaggerated cute chibi proportions, big expressive eyes - rendered with 3D lighting and materials: glossy specular highlights, soft 3D shadows, high saturation, bright punchy colours. Looks like 2D anime but lit like 3D. Family-friendly children's animation, cinematic 16:9 frame, no text, no subtitles, no watermark. Warm golden afternoon sunlight over the African savanna, soft volumetric sunbeams through the dust, gentle rim light on the feathers.
```

### 角色块（`brief.json` 的 `character`，全片逐字复用）

```
Ozzy, a tall ostrich: fluffy black-and-white plumage with white tail and wing feathers, a long slender pale neck, a small head with big dark eyes and long eyelashes, a flat broad pale beak, and two very long powerful pale-grey legs with two toes each. No collar, no accessories.
```

### 分镜护栏（脚本自动附加）

```
EXACTLY ONE character in the entire frame. No second copy of the character, no other animals, no humans.
```

---

## 七、待办

- [x] 剧本 v2（本文件，20 镜 / 57.0s）
- [x] `brief.json`（机器交接契约）
- [ ] **矛盾 2 决策** → 是否接受"群居句只由字幕承载"
- [ ] 角色三视图 + 九宫格表情图 → 用户确认（检查点 C4 / C5）
- [ ] 单角色参考图 `character/ozzy_ref.png`
- [ ] 20 张分镜图（首帧）+ 分镜板 → 用户确认（C6）
- [ ] 20 段视频片段（单首帧锚定）
- [ ] 双语字幕渲染 + BGM
- [ ] 配音方案（候选试听 → C7）
- [ ] 成片合成与验收（C8）