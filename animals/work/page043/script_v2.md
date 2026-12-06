# 《小毛驴 Dilly》分镜脚本 · v2（连贯性修订版）

> 依 `skills/kids-english-video`（**G1：剧本审查 + 连贯性检测**）重写，替换 `pages/page043/script.md`（旧 18 镜草稿，保留不删）
> 原型：`pages/page043/page043.png`「41 关于驴可以教的英语」（9 句英文 + 3 个部位标签 `ear` / `leg` / `tail`）
> 主角：**小毛驴 Dilly**（单独出场）｜风格：**C · 2D+3D 混合**｜生视频：内网 `h3-ref2v`
> 总时长：**57.0 秒 / 20 镜**（每镜 2.4–3.2s，均值 2.85s）｜上限 60s

---

## 一、相对 v1 的改动（审查与矛盾清单）

| # | 类型 | 问题 | 采纳方案 | 处理 / 代价 |
|:--:|:--:|:---|:---|:---|
| 1 | **阻断（已处理）** | 旧稿 S09「毛驴背上驮着两袋粮食」配 `In some places, people use them to carry things or help with farm work.`，S10 又让「**农场主**摸摸它的头」——**人类入画**，直接违反「全片无人类」 | **删人类**：该句拆 2 镜落在**它自己**身上——**S10 拉着小木车沿石子小路走（carry things）** + **S11 背着草捆走过干草堆（help with farm work）**；两镜 `scene` 与 `motion` 双处写死「no people and no other animal anywhere」「the cart has no driver」 | 字幕逐字不动、画面零人类；**代价**：失去「主人摸头」的温情点，改用「独自把活干完、稳稳走过草堆」承担 |
| 2 | **阻断（已处理）** | 旧稿 S13–S15「小朋友跑过来 → 毛驴蹭小朋友的手 → 小朋友摸头」配 `They are also friendly and can become good friends with humans.`——**人类入画**（同 1） | **删人类**：该句拆 2 镜——**S12 对镜头友好地眨眼（friendly）** + **S13 用白口鼻蹭木栅栏、竖起两只长耳朵（good friends）**；`scene` 写死「no people」 | 友好感由「对镜头眨眼 + 蹭栅栏」承担；**代价**：字幕讲「和人类成为好朋友」，画面里没有人类（同 page031「雌孔雀句落在同一只雄孔雀身上」口径） |
| 3 | **阻断（已处理）** | 旧稿无「马」，但海报末句 `Although donkeys might not run as fast as horses, ...` 直译会**引入马（第二只动物）**，违反「全片只有一个角色、无第二只动物」 | **画面不出现马**：该句拆 2 镜——**S14 它自己沿小路小跑一段、两只长耳朵上下甩动** + **S15 站定、偏头、慢慢眨眼（important and lovely）**；`scene` 与 `motion` 双处写死「no horse appears anywhere」 | 「跑不过马」由**它自己的小跑动作**承担；**代价**：字幕出现 horses、画面无马，属本页第二处字幕—画面不完全对齐，需在 C6 复核确认 |
| 4 | 事实不符（已处理） | 旧稿 S05「特写短而浓密的灰色毛」配 `... different colors like gray, brown, or black.`——**画面里只有一种灰**，与「毛色可以不同」对不上；海报旁的灰/棕/黑**毛色块图标**若照拍会变成第二只动物或贴图 | S06 改为**同一身灰毛在暖光与阴影下读出三种色阶**（背脊被阳光照到的银灰 / 髋部被低角度光擦过的暖棕 / 腹下深阴影里的近黑），**不引入第二只驴、不改角色配色**，色块图标不进画面 | 「不同毛色」有画面依据；**代价**：S06 是本页高风险镜之一（模型可能画成花斑），G3 体检列为必查项 |
| 5 | 事实不符（已处理） | 旧稿把 `A donkey has four legs and a tail.` 压进 S03 一镜（四条腿 + 尾巴两件事），把 `They have short, thick fur that can be different colors like gray, brown, or black.` 压进 S05 一镜（短毛 + 多色两件事） | 按 **page031 / page040 既有口径**拆句：**S02+S03**（四条腿 / 一条尾巴）、**S05+S06**（短厚毛 / 不同毛色）、**S10+S11**（搬运东西 / 帮忙干农活）、**S12+S13**（友好 / 好朋友）、**S14+S15**（跑不快 / 重要又可爱） | 海报 9 句**全覆盖**，见 §四；部位标签 `leg` / `tail` / `ear` 分别由 **S02 / S03 / S07** 承载 |
| 6 | 剧本逻辑（已处理） | 旧稿有「水槽喝水」「开心甩尾叫一声」「小毛驴从栅栏后跑来」「小朋友 + 毛驴夕阳同框」等**海报外情节**，且中途凭空冒出第二只毛驴与人类，动机链断裂 | 删除全部海报外情节与第二只动物；结构改为**三段式**：认识它（S01–S08）→ 它干的活（S09–S11）→ 它的性格与结尾（S12–S20）。结尾由**小跑收势（S16）→ 原地转身（S17）→ 走回干草堆吃草（S18）→ 安顿半闭眼（S19）→ 金色天光拉远（S20）**收束，全部落在本页场景（木栅栏 + 干草堆 + 石子小路）之内 | 每镜只讲一件事；**代价**：删除「喝水 / 小毛驴」两个萌点，结尾改成安静的收束 |
| 7 | 可执行性（已处理） | 旧稿 18 镜 × 3.0s = **54.0s**，与 57.0s 不符；单镜 3–4s **超过 3.2s 上限**；且**没有逐镜时间码** | v2 **20 镜 / 57.0s**，单镜 **2.4–3.2s**，逐镜时间码与衔接见 §三 | 动作镜给足（S01 开场 3.2s / S08 听声音 3.0s / S10 拉车 3.0s / S13 蹭栅栏 3.0s / S14 小跑 3.0s / S17 转身 3.0s），静态知识点镜压到 2.4–2.8s |
| 8 | 视觉流（已处理） | 旧稿**没有定义屏幕方向**，「拉车走」「走回院子」「转头」多次无交代反向，且场景在小路 / 田地 / 水槽之间瞬移 | 锁定轴线（**木栅栏与石子小路恒在画面左、干草堆恒在画面右**），场景只保留本页三件道具；**S17 是全片唯一一次反向**并用「原地转身」明确交代，已在 `screen_direction` 里点名 | 见 §二 |
| 9 | 待知悉 | 海报上的排版素材：上半部分**棕色驴实拍照片**（侧身、头朝左）+ `ear` / `leg` / `tail` 三个标签框、左下**灰色卡通驴**、右侧**秀肌肉的健美先生图标**、**灰 / 棕 / 黑三个毛色块图标**、**粉色大耳朵卡通驴头**、右下**绿色简笔驴**（低头吃草）、奔跑驴插图、页眉「41 关于驴可以教的英语」 | 照片与图标**全部是排版素材，不进画面**；全片只画一只 Dilly；`ear` / `leg` / `tail` 三个标签已含在 **S07 / S02 / S03** 的句子里 → **不单独占镜**；页眉是标题、**不落字幕** | 全片**不出现任何文字、招牌、地图、UI**（硬约束） |
| 10 | 待知悉 | 主角名与开场句 | 采用 **Dilly**（本批新增命名，可改）；海报 `raw_text` 无「Today, let's talk about…」句，S01 沿用 page002 / page031 / page040 的既有开场句作为**补充句 1**（全片仅此 1 句补充） | 补充句不计入海报覆盖率 |

**本版无遗留阻断项**：矛盾 1 / 2 / 3 / 6 已按「单角色 + 无人类 + 海报原句 100% 覆盖 + 一句一镜」处理完毕，无「待你选」的选项。

---

## 二、屏幕方向锁定（全片不可翻转）

```
【农场小院】 木栅栏 + 石子小路（沿路向田野方向的远方）← 左 ····· 画面 ····· 右 → 干草堆（小院这一侧 · 回家的方向）
【回草堆段】 木栅栏与石子小路方向 ← 左 ····· 画面 ····· 右 → 干草堆（回程目标）
```

- **S01–S16**：Dilly 统一朝**左**（出场 → 四条腿 → 尾巴 → 结实 → 短厚毛 → 毛色 → 大耳朵 → 听得很清楚 → 勤劳走路 → 拉小木车 → 背草捆 → 眨眼 → 蹭栅栏 → 小跑 → 站定可爱 → 收势停下）
- **S17：全片唯一一次反向** —— 用「**原地转身**」明确交代（头从左摆到右、四条腿交叉转身），之后朝**右**
- **S18–S20**：承接 S17 的朝右方向（走回干草堆吃草 → 半闭眼安顿 → 金色天光拉远），不再反向
- **道具位置写死**：木栅栏与石子小路恒在**左**；干草堆恒在**右**，跨镜不漂移
- **局部镜**（S02 四条腿 / S03 尾巴 / S05 短厚毛）：`scene` 里写死「其余部位出画、no eyes, no head, no body」

> 例外镜点名：**仅 S17**（原地转身朝右）；S18–S20 是 S17 转向后的自然延续，不另计例外。
> **全片无空镜**：20 镜全部有角色入画，因此 `brief.json` 里**不出现 `"guard": false`**（与 page031 / page040 统一口径：无角色的宽景会被模型强行塞进角色）。

---

## 三、分镜表（20 镜 / 57.0s）

> 每镜均含 **主体 / 动作（起→中→止）/ 镜头 / 衔接** 四要素。单镜连续动作 ≤ 3 个，一镜只讲一件事。

### 第一幕 · 农场小院：出场与四条腿（3 镜 · 8.4s）

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接（上一镜末帧 → 本镜首帧） | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S01 | 0:00.0–0:03.2 | 3.2 | Dilly 出场（农场小院 · 木栅栏 · 干草堆 · 石子小路） | 尘土在暖光里飘 → Dilly 站定、两只长耳朵轻转 → 小院归于静 | 大远景，平视，缓慢推近 | —（开场） | **Today, let's talk about the donkey.**（补充句 1）<br>今天，让我们聊一聊驴。 |
| S02 | 0:03.2–0:06.0 | 2.8 | 四条细腿（**仅腿与石子入画**） | 一只前蹄落下 → 四条细腿站正、重心一沉 → 蹄子踩稳不动 | 极微距（其余部位全部出画） | S01 尾「小院归于静」 → 本镜首「四条腿已入画、前蹄刚落」 | **A donkey has four legs,**<br>驴有四条腿， |
| S03 | 0:06.0–0:08.4 | 2.4 | 小尾巴（**仅尾巴与栅栏入画**） | 尾巴轻抬 → 朝一侧甩一次、赶走一只飞虫 → 垂回定住 | 极微距 | S02 尾「蹄子踩稳」 → 本镜首「尾巴已入画、刚开始抬起」 | **and a tail.**<br>和一条尾巴。 |

### 第二幕 · 认识 Dilly：身体与本事（5 镜 · 14.2s）

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S04 | 0:08.4–0:11.2 | 2.8 | Dilly 全身（个子不大但结实） | 四条腿站宽 → 挺起胸、脖子压低 → 定住不动 | 中景，平视 | S03 尾「尾巴垂回定住」 → 本镜首「四条腿刚开始站宽」 | **Donkeys are usually not very big, but they are strong.**<br>驴通常体型不大，但很强壮。 |
| S05 | 0:11.2–0:14.0 | 2.8 | 肩上的短厚毛（**仅皮毛入画**） | 短毛在暖风里掀起一次 → 两根散毛飘走 → 毛面摊平不动 | 微距 | S04 尾「挺胸定住」 → 本镜首「肩毛已入画、刚开始掀起」 | **They have short, thick fur**<br>它们有着短而浓密的毛， |
| S06 | 0:14.0–0:16.8 | 2.8 | 背与髋的同一身灰毛（三种色阶） | 重心一移 → 光在毛面上滑过、三档色阶深浅各变一次 → 定住 | 中近景 | S05 尾「毛面摊平」 → 本镜首「背与髋已入画、重心刚开始移动」 | **that can be different colors like gray, brown, or black.**<br>毛色可以是灰色、棕色或黑色等不同的颜色。 |
| S07 | 0:16.8–0:19.6 | 2.8 | 两只向外支棱的长耳朵（头入画） | 抬头 → 两只长耳朵向两侧张开到最大 → 头定住、耳朵保持张开 | 中近景 | S06 尾「色阶定住」 → 本镜首「头刚开始抬起」 | **Donkeys have big ears that stick out.**<br>驴有向外支棱着的大耳朵。 |
| S08 | 0:19.6–0:22.6 | 3.0 | 竖耳倾听（头入画） | 两只耳朵朝左前方转 → 头微微偏、耳尖一颤 → 保持倾听姿态 | 中近景 | S07 尾「耳朵保持张开」 → 本镜首「耳朵刚开始朝左前方转」 | **They can hear very well with those ears.**<br>它们靠这些耳朵能听得很清楚。 |

### 第三幕 · 它干的活（3 镜 · 8.8s）

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S09 | 0:22.6–0:25.6 | 3.0 | Dilly 沿石子小路稳稳走 | 一只前蹄迈出 → 低头连走两步、蹄下扬尘 → 继续走不停 | 中景，跟移 | S08 尾「保持倾听姿态」 → 本镜首「前蹄刚开始迈出」 | **Donkeys are very hardworking.**<br>驴非常勤劳。 |
| S10 | 0:25.6–0:28.6 | 3.0 | Dilly 拉着小木车（全身侧面） | 肩膀顶住车辕 → 两轮小车滚起来、草捆随车轻颠 → 稳稳朝左拉走 | 全身侧面，跟移 | S09 尾「继续走不停」 → 本镜首「肩膀已顶住车辕、车轮刚开始转」 | **In some places, people use them to carry things**<br>在一些地方，人们用它们来搬运东西， |
| S11 | 0:28.6–0:31.4 | 2.8 | Dilly 背着草捆走过干草堆 | 背上草捆颠一下、挪正 → 走过干草堆两步 → 继续朝左走不停 | 中景，跟移 | S10 尾「稳稳朝左拉走」 → 本镜首「草捆在背上刚开始颠动」 | **or help with farm work.**<br>或帮忙干农活。 |

### 第四幕 · 它的性格（4 镜 · 11.6s）

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S12 | 0:31.4–0:34.2 | 2.8 | Dilly 对镜头眨眼（头入画） | 头转向镜头 → 一只眼慢慢闭上、友好地眨一次 → 头停住、轻轻再眨一下 | 中近景 | S11 尾「继续朝左走不停」 → 本镜首「头刚开始转向镜头」 | **They are also friendly**<br>它们也很友好， |
| S13 | 0:34.2–0:37.2 | 3.0 | Dilly 蹭木栅栏（头与栅栏入画） | 白口鼻贴上横栏 → 沿木纹蹭一次、顶一下木头 → 竖起两只长耳朵、满足地停住 | 中近景 | S12 尾「头停住、再眨一下」 → 本镜首「白口鼻刚开始贴上横栏」 | **and can become good friends with humans.**<br>能和人类成为好朋友。 |
| S14 | 0:37.2–0:40.2 | 3.0 | Dilly 沿小路小跑（全身侧面） | 后腿一蹬、前蹄离地 → 轻快小跑、两只长耳朵上下甩动 → 朝左跑出、身后扬尘 | 全身侧面，跟移 | S13 尾「竖起耳朵停住」 → 本镜首「后腿已蹬地、前蹄刚离地」 | **Although donkeys might not run as fast as horses,**<br>虽然驴可能不像马跑得那么快， |
| S15 | 0:40.2–0:43.2 | 3.0 | Dilly 站定（important and lovely） | 头微微偏一点 → 慢慢眨一次眼、两只长耳朵放松 → 站在光里不动 | 中景，平视 | S14 尾「朝左跑出、身后扬尘」 → 本镜首「头刚开始偏过来」 | **they are still very important and lovely animals.**<br>但它们仍然是非常重要和可爱的动物。 |

### 第五幕 · 收势 · 回草堆 · 收束（5 镜 · 13.8s）

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S16 | 0:43.2–0:45.8 | 2.6 | Dilly 收势停下喘气 | 再迈最后一步 → 四条腿并齐、长长呼一口气 → 站定、耳朵放松 | 中景，平视 | S15 尾「站在光里不动」 → 本镜首「最后一步刚开始迈出」 | *（无字幕 · 蹄声与喘气）* |
| S17 | 0:45.8–0:48.8 | 3.0 | Dilly 原地转身（**全片唯一反向**） | 前蹄踩住不动 → **原地转身**（头从左摆到右、四条腿交叉）→ 站定、面朝右 | 全身侧面，机位固定 | S16 尾「站定、耳朵放松」 → 本镜首「前蹄刚踩住、身体开始转」 | *（无字幕 · 转身的蹄声与扬尘）* |
| S18 | 0:48.8–0:51.6 | 2.8 | Dilly 在干草堆边吃草（朝右） | 白口鼻埋进干草 → 叼起一口、侧头咀嚼 → 咽下、抬一下嘴 | 中景，平视 | S17 尾「站定、面朝右」 → 本镜首「白口鼻刚开始埋进干草」 | *（无字幕 · 嚼干草的窸窣声）* |
| S19 | 0:51.6–0:54.0 | 2.4 | Dilly 半闭眼安顿（朝右） | 眼皮慢慢垂下 → 从鼻子呼一口气、颈毛蓬起 → 半闭眼静住 | 中近景，平视 | S18 尾「咽下、抬一下嘴」 → 本镜首「眼皮刚开始垂下」 | *（无字幕 · 平缓的呼吸）* |
| S20 | 0:54.0–0:57.0 | 3.0 | Dilly + 整座农场小院 | 在干草堆边静止、耳朵轻抖一次 → 镜头缓慢拉远拉高 → 露出金色天光下的整个小院 | 大远景拉远（收尾） | S19 尾「半闭眼静住」 → 本镜首「身体已完全静下来」 | *（无字幕 · 傍晚的暖风与远处虫鸣）* |

**合计：57.0 秒 / 20 镜**（单镜 2.4–3.2s，均值 2.85s）

---

## 四、知识点覆盖核对（海报全部台词）

| 海报台词（`raw_text`，逐字） | 落点 |
|:---|:---:|
| A donkey has four legs and a tail. | **S02–S03** ✅（拆 2 镜） |
| Donkeys are usually not very big, but they are strong. | **S04** ✅ |
| They have short, thick fur that can be different colors like gray, brown, or black. | **S05–S06** ✅（拆 2 镜） |
| Donkeys have big ears that stick out. | **S07** ✅ |
| They can hear very well with those ears. | **S08** ✅ |
| Donkeys are very hardworking. | **S09** ✅ |
| In some places, people use them to carry things or help with farm work. | **S10–S11** ✅（拆 2 镜） |
| They are also friendly and can become good friends with humans. | **S12–S13** ✅（拆 2 镜） |
| Although donkeys might not run as fast as horses, they are still very important and lovely animals. | **S14–S15** ✅（拆 2 镜） |
| *（补充句 1）* Today, let's talk about the donkey. | S01 |
| （页眉）41 关于驴可以教的英语 | 标题、非句子 → 不落字幕 |
| 部位标签 `ear` / `leg` / `tail` | 已含在 **S07** / **S02** / **S03** 的句子里 → 不单独占镜 |

> 拼接自检：S05 + S06 按序拼回 = `They have short, thick fur that can be different colors like gray, brown, or black.`；S10 + S11 = `In some places, people use them to carry things or help with farm work.`；S14 + S15 = `Although donkeys might not run as fast as horses, they are still very important and lovely animals.`（与海报逐字一致）。

**9/9 海报句子全覆盖（100%），共 15 条字幕**（S01 为补充句，句式与 page002 / page031 / page040 的既有开场句同构，全片仅此 1 句补充）；
**无字幕镜 5 个**（S16–S20）；**空镜 0 个**（全片 20 镜都有角色入画）。

> 注 1：五句复合句按 **page031 / page040 既有口径**拆成 2 镜，**字幕按句分段、用词逐字不改**，仅加分句逗号（`A donkey has four legs,` / `They have short, thick fur` / `In some places, people use them to carry things` / `They are also friendly` / `Although donkeys might not run as fast as horses,`），不新增任何词汇；中文同样逐字照抄（`驴有四条腿，` / `和一条尾巴。` 等）。
> 注 2：海报**没有**「驴喝水」「驴叫」「小驴」之类的句子，本版也**不新增任何海报外台词**（旧稿里为「水槽 / 小毛驴 / 小朋友」编造的情节全部删除）。
> 注 3：**含人类的两句（S10–S11、S12–S13）与含马的一句（S14–S15）按单角色 / 无人类口径处理**：字幕逐字保留，画面里没有任何人、没有马、没有第二只动物，`scene` 与 `motion` 双处写明 `no people` / `no horse appears anywhere`。这是本页仅有的三处字幕—画面不完全对齐，需在 C6 分镜复核时确认可接受。

---

## 五、情绪曲线

```
明朗(小院暖光出场) → 憨实(四条细腿踩稳石子) → 俏皮(小尾巴甩走飞虫)
  → 结实(个子不大但挺胸) → 柔软(短厚毛微距) → 好奇(同一身灰毛读出三种色阶)
  → 神气(长耳朵向外张开) → 机警(竖耳听得很清楚) → 踏实(低头稳稳走路)
  → 卖力(拉着小木车) → 勤快(背着草捆走过草堆) → 温柔(对镜头友好眨眼)
  → 亲昵(蹭木栅栏、竖起耳朵) → 轻快(沿小路小跑、耳朵上下甩)
  → 可爱(站定在光里慢慢眨眼) → 收势(停下喘气) → 回转(原地转身)
  → 满足(在干草堆边吃草) → 安顿(半闭眼静住) → 治愈(金色天光下镜头拉远)
```

---

## 六、生成参数

| 项 | 值 |
|:---|:---|
| 风格 | **C · 2D+3D 混合**（动漫造型 + 描边 + 3D 打光材质） |
| 光影块 | `Warm golden afternoon sunlight over the farm yard, soft dusty light beams across the haystack, gentle rim light on the donkey's grey fur and white muzzle, long soft shadows on the stone path.` |
| 角色基准图 | `character/ref.png`（**单角色参考图**：一只 Dilly、全身、平背景；不用三视图直接作参考） |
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
no text, no subtitles, no watermark. Warm golden afternoon sunlight over the farm yard,
soft dusty light beams across the haystack, gentle rim light on the donkey's grey fur and
white muzzle, long soft shadows on the stone path.
```

### 角色块（全片逐字复用）

```
Dilly, a small friendly donkey: short thick soft grey fur over his body, a white muzzle,
two long grey ears that stick out sideways, four slim thin legs with small dark hooves,
and a short thin tail with a dark tuft. No collar, no accessories.
```

### 唯一性护栏（由脚本自动追加，逐字复用）

```
EXACTLY ONE character in the entire frame. No second copy of the character, no other animals,
no humans.
```

### 场景块要点（写死方向与道具位置，防跨镜漂移）

```
农场小院：木栅栏与石子小路恒在画面 LEFT；干草堆恒在画面 RIGHT。
局部镜（S02 四条腿 / S03 尾巴 / S05 短厚毛）：scene 里写死「其余部位出画、no eyes, no head, no body」。
S10 / S11（含人类的搬运句）：画面里**只有一只驴**，scene 与 motion 双处写明「no people and no
                    other animal anywhere」「the cart has no driver」；活由**它自己拉车 / 背草捆**承担。
S12 / S13（含人类的友好句）：画面里**没有人类**，友好由**对镜头眨眼 + 蹭木栅栏**承担。
S14 / S15（含马的句子）：scene 与 motion 双处写明「no horse appears anywhere」；「跑不快」由**它自己
                    小跑一段、长耳朵甩动**承担。
S06（**本页高风险镜**）：同一身灰毛在暖光与阴影下读出银灰 / 暖棕 / 近黑三档色阶，**不出现第二只驴、
                    不改角色配色、不出现色块贴图**；G3 体检（C6）列为必查项。
全片无空镜：20 镜都有角色入画，brief.json 里不出现 "guard": false。
```

### 分组与检查点（`references/staged-generation.md`）

| 组 | 命令 | 出口判据 |
|:--:|:---|:---|
| G2 | `python3 skills/kids-english-video/scripts/gen_character.py --brief pages/page043/brief.json --out pages/page043/character` | `turnaround.png` / `expressions.png` / `ref.png` 三张齐（三视图里**必须只有一只小毛驴**，否则先修参考图） |
| G3 | `python3 skills/kids-english-video/scripts/gen_storyboard.py --brief pages/page043/brief.json --out pages/page043/storyboard --jobs 3` + `make_sheet.py` | 20 张 `shotNN.png` + `sheet.png`；**G3 后必停人工复核（C6）**，重点查 **S06 有没有画成花斑或第二只驴**、**S10 / S11 / S12 / S13 有没有多出人类**、**S14 有没有多出一匹马**、**S02 / S03 / S05 是否被画成全身**、屏幕方向是否左右颠倒 |
| G4 | `gen_clips.py`（**建议独立会话**，2–3 路并行） | 20 段 `clips/shotNN.mp4` |
| G5 | 字幕 / 配音 / 配乐 / 合成 | `final/movie.mp4` |

---

## 七、待办

- [x] 剧本 v2（本文件，20 镜 / 57.0s）
- [x] `brief.json`（机器交接契约，20 镜、时长精确 57.0）
- [ ] 角色定妆（G2）：Dilly 三视图 + 九宫格表情 + 单角色参考图 → 用户确认（检查点 C4 / C5）
- [ ] 分镜图（G3）：20 张首帧 + 分镜板 → **G3 后必停复核（C6）**，**S06 毛色镜、S10–S13 无人类镜、S14 无马镜列为必查项**
- [ ] 视频片段（G4，另一个会话执行）
- [ ] 字幕 / 配音 / 配乐 / 合成（G5）


---

## 八、G3 迭代记录（分镜重出与 `scene` 改写）

> G3 出图后逐镜体检发现：**凡是 `scene` 里点名角色的「部位特写镜」（眼睛 / 喙 / 爪 / 腿 / 毛），模型一律给全身或近景**——角色块 + 单角色参考图会把模型拉回「完整角色」。把 `scene` 的**主体换成部位/材质本身**（去掉角色名）后，材质类微距稳定通过。下表是本次为过质检所做的改动与结果，`brief.json` 已同步；被接受的镜次记录在 `storyboard/qa.json` 的 `summary.accepted`，原图留底 `storyboard/_prev/`。

| 镜 | 改动 | 原因 | 结果 |
|:--:|:---|:---|:---|
| shot02 | `scene` 改写为「四条腿当主体」（`EXTREME MACRO CLOSE-UP of four thin grey legs … filling the frame`），并重出 | 原写法点名角色时模型给全身 | ✅ 通过 |
| shot06 | 重出 2 次 | 中近景「同一身灰毛三种色阶」模型给全身站姿 | **已接受** |
