# 《双峰驼 Cami》分镜脚本 · v2（连贯性修订版）

> 依 `skills/kids-english-video`（**G1：剧本审查 + 连贯性检测**）重写，替换 `pages/page042/script.md`（旧 18 镜草稿，保留不删）
> 原型：`pages/page042/page042.png`「40 关于骆驼可以教的英语」（8 句英文 + 4 个部位单词标签）
> 主角：**双峰驼 Cami**（单独出场）｜风格：**C · 2D+3D 混合**｜生视频：内网 `h3-ref2v`
> 总时长：**57.0 秒 / 20 镜**（每镜 2.6–3.2s，均值 2.85s）｜上限 60s

---

## 一、相对 v1 的改动（审查与矛盾清单）

| # | 类型 | 问题 | 采纳方案 | 处理 / 代价 |
|:--:|:--:|:---|:---|:---|
| 1 | **阻断（已处理）** | 旧稿 S17「远处**一队骆驼**驮着货物走来，与这只骆驼会合」、S18「**驼队**排成一列，在夕阳下的沙漠中缓缓前行」——需要第二只（乃至一整队）骆驼，直接违反「全片只有一个角色、无第二只动物」 | 按**单角色口径**：驼队线**整体删除**。结尾改为 **S15 沙丘脊上停下 → S16 长睫毛慢慢眨一次 → S17 回头望一眼绿洲 → S18 屈腿卧下 → S19 卧在暖沙上歇息 → S20 夕阳拉远** | 字幕逐字不动、画面只有一只 Cami；**代价**：失去「驼队会合」的热闹收尾，改用「独自卸下一天的行程、在落日里卧下」的安静收束 |
| 2 | **阻断（已处理）** | 海报末句含**人类**（`help people travel long distances`），旧稿 S09 又写成「驮着两捆货物，像**商队的一员**」——引入人类与商队 | **删人类 / 商队**：改为**它自己背着两捆干草与一卷苇席**走在沙丘上（S13 在绿洲边站起、背上已系好草捆 → S14 背货沿沙丘脊走远）。S13 / S14 的 `scene` 里显式写明 `no humans, no second camel, no other animal` | 「搬运重物 / 长途旅行」由**它自己的负重行走**承担；**代价**：字幕讲 `people`，画面没有人（同 page031「雌孔雀句落在同一只雄孔雀身上」口径） |
| 3 | **阻断（已处理）** | 海报句 2「two humps on their backs **or just one**, depending on the type」——若按字面画出单峰驼，就是**第二只动物** | 主角固定为**双峰驼 Cami**；「或者一个」由**旁白承担**，画面**只画它自己**。S05 的 `scene` 写死 `She is the only camel and the only animal in the frame - no second camel, no single-humped camel` | 海报 8 句仍 100% 覆盖；**代价**：字幕讲「或者一个」，画面是双峰（同 page031 / page039 口径） |
| 4 | 事实不符（已处理） | 旧稿 S05「画面以**半剖视角**展示驼峰里满满的脂肪，像一个小仓库」——剖视/透视不属于本片 2.5D 卡通口径，且会破坏角色一致性 | 改为 **S06 驼峰顶部微距**：厚实蓬松的绒毛 + 圆润饱满的轮廓，承担 `These humps are full of fat.` | 不做剖视，角色始终是同一只骆驼 |
| 5 | 事实不符（已处理） | 旧稿 S12「展示骆驼在沙漠中走了很多天，**太阳升起又落下（时间流逝感）**」——AI 视频模型做不出延时，且单镜动作过载 | 改为 **S11 一镜**：它在辽阔沙海里**不停步地走 + 镜头缓慢左移**，热浪沿地平线浮动，承担「长时间不喝水」 | 「耐渴」由**持续行走 + 干旱环境**承担，不做时间流逝 |
| 6 | 剧本逻辑（已处理） | 旧稿 S10 烈日下 / S11 停歇 / S13 发现绿洲 / S16 心满意足等**无字幕过渡镜**，且动机链断裂（「眼睛亮了、加快脚步」凭空出现；「走到水边」没有交代怎么到的） | 删除无字幕过渡镜；结构改为**三段式**：认识它（S02–S08）→ 沙地上的本事与喝水（S09–S12）→ 负重长途与日落收束（S13–S20）。**一句一镜、一镜只讲一件事** | 每镜只承担一个信息点；**代价**：删掉「烈日下 / 停歇 / 心满意足」三处氛围镜 |
| 7 | 可执行性（已处理） | 旧稿 18 镜、S13–S15 为 **4.0s（超过 3.4s 上限）**，且**没有逐镜时间码** | v2 **20 镜 / 57.0s**，单镜 **2.6–3.2s**，逐镜时间码与衔接见 §三 | 动作镜给足（S08 烈日 3.2s / S11 长途 3.2s / S14 负重走远 3.0s），静态知识点镜压到 2.6–2.8s |
| 8 | 视觉流（已处理） | 旧稿**没有定义屏幕方向**，S13 发现绿洲 → S14 走向绿洲 → S15 低头喝水之间方向无交代，观众会迷失 | 锁定轴线（**远处的绿洲与低垂的太阳恒在画面左，开阔沙丘与沙丘脊恒在画面右**）；**S13 是全片唯一一次反向**，用「喝完水站起来后**原地转身**」明确交代，已在 `screen_direction` 里点名 | 见 §二 |
| 9 | 拼写（已处理） | 海报第 4 句印的是 `Camels have thick fur to keep them **war** and protect them from the hot sun during the day.`——`war` 是 `warm` 漏了一个 `m`（已把海报原图该行放大 2× 逐字复核，**海报本身就这么印**，不是识别误差） | 按 **page032 / page034 的既有口径**（海报错拼一律改用正确拼写并记账）：`shot08.sub_en` 改为 `keep them **warm** and protect them…`，**只动一个词**，画面/时长/中文都不动 | 交付物是英语教学片，读出错词比「与海报逐字一致」代价大；已同步改 `brief.json`（见 §一 #9 与 §七） |
| 10 | 待知悉 | 海报上的**排版素材**：页眉「40 关于骆驼可以教的英语」、主体**双峰驼照片**与 `leg` / `hump` / `thick fur` / `foot` 四个部位标签、**单峰驼写实插图**、沙漠行走实拍照片、黄色太阳图标、**拟人水杯图标（`DRINK ME`）**、右下角背货卡通骆驼 | 照片与图标**全部不进画面**：四个部位单词由 **S03 leg / S04 hump / S07 thick fur / S09 foot** 承担；**水潭与拟人水杯都是排版素材**，`drink a lot of water at once` 由 **S12「沙漠里的水潭 + 低头喝水」**承担；页眉是标题、**不落字幕** | 全片**不出现任何文字、招牌、地图、UI** |
| 11 | 待知悉 | 主角名与开场句 | 采用 **Cami**（本页新增命名，可改）；海报 `raw_text` 无「Today, let's talk about…」句，S01 沿用 page002 / page030 / page031 / page040 的既有开场句作为**补充句 1**（全片仅此 1 句补充） | 补充句不计入海报覆盖率 |
| 12 | 待知悉 | 长句拆分与**中文字幕分段** | 五句复合句拆 2 镜；中英文**各自按同一语义点分段**，中文**拼接后与海报中文逐字一致（仅加分句标点）**，例：S13「骆驼在搬运重物」+ S14「和帮助人们长途旅行方面非常有用。」 | 字幕逐字核对见 §四 |

**本版无遗留阻断项**：矛盾 1 / 2 / 3 / 6 已按「单角色 + 海报原句 100% 覆盖 + 一句一镜」处理完毕；#9 海报错拼按既有口径改为 `warm` 并记账，无「待你选」的选项。

---

## 二、屏幕方向锁定（全片不可翻转）

```
【沙漠段】  远处的一小片绿洲（棕榈 · 水潭）与低垂的太阳 ← 左 ····· 画面 ····· 右 → 开阔沙丘与沙丘脊
【长途段】  绿洲（已在身后）与太阳 ← 左 ····· 画面 ····· 右 → 前进方向（背草捆走远）
```

- **S01–S12**：Cami 统一朝**左**（出场 → 庞大身躯 → 长腿 → 双驼峰 → 独自站在沙丘上 → 驼峰微距 → 厚皮毛 → 烈日 → 宽平脚掌 → 轻松走过沙地 → 长途不喝水 → 低头喝水）
- **S13：全片唯一一次反向** —— 用「**喝完水站起来后原地转身**」（头从左摆到右）明确交代，之后朝**右**
- **S14–S20**：承接 S13 的朝右方向（背草捆走远 → 沙丘脊上停下 → 眨眼 → 回头望绿洲 → 屈腿卧下 → 卧着歇息 → 夕阳拉远），不再反向
- **道具位置写死**：绿洲 / 棕榈 / 水潭 / 低垂的太阳恒在**左**，跨镜不漂移
- **局部镜**（S03 腿 / S06 驼峰 / S07 皮毛 / S09 脚掌）：`scene` 里写死「其余部位出画、no eyes / no head / no legs / no humps / no tail」

> 例外镜点名：**仅 S13**（喝完水站起、原地转身朝右）；S14–S20 是 S13 转向后的自然延续，不另计例外。
> **全片无空镜**：20 镜全部有角色入画，因此 `brief.json` 里**不出现 `"guard": false`**（与 page027–page042 的统一口径一致：无角色的宽景会被模型强行塞进角色）。

---

## 三、分镜表（20 镜 / 57.0s）

> 每镜均含 **主体 / 动作（起→中→止）/ 镜头 / 衔接** 四要素。单镜连续动作 ≤ 3 个，一镜只讲一件事。

### 第一幕 · 金色沙漠：出场（1 镜 · 3.2s）

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接（上一镜末帧 → 本镜首帧） | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S01 | 0:00.0–0:03.2 | 3.2 | Cami 出场（金色沙漠 · 沙丘 · 远处绿洲） | 沙尘掠过沙丘脊 → 它站定、头微微转向左 → 沙漠归于安静 | 大远景，平视，缓慢推近 | —（开场） | **Today, let's talk about the camel.**（补充句 1）<br>今天，让我们聊一聊骆驼。 |

### 第二幕 · 认识骆驼：身躯 · 驼峰 · 皮毛（7 镜 · 19.8s）

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S02 | 0:03.2–0:06.2 | 3.0 | Cami 全身（庞大的身躯） | 四脚站定、胸膛随呼吸抬起 → 厚毛在热风里起波 → 侧身站定不动 | 中景，平视 | S01 尾「沙漠归于安静」 → 本镜首「它已站在沙丘上、四脚站定」 | **Camels have a big body**<br>骆驼有庞大的身躯， |
| S03 | 0:06.2–0:08.8 | 2.6 | 四条长腿（**仅腿与沙地入画**） | 前腿抬起迈出一步 → 宽平脚掌踩进沙里、沙粒挤起 → 停步、四腿站定 | 低机位仰拍 | S02 尾「侧身站定不动」 → 本镜首「一条前腿刚抬离沙面」 | **and long legs.**<br>和长长的腿。 |
| S04 | 0:08.8–0:11.6 | 2.8 | 背上两个驼峰（**仅背部与驼峰入画**） | 两峰随步子轻晃 → 峰顶浅色长毛摇动 → 身体稳住、驼峰静止 | 中近景，平视 | S03 尾「四腿站定」 → 本镜首「两峰已入画、正随步子轻晃」 | **Camels have two humps on their backs**<br>骆驼的背上有两个驼峰， |
| S05 | 0:11.6–0:14.4 | 2.8 | Cami 独自站在沙丘上（头略转向镜头） | 头转向镜头 → 长睫毛眨一次眼 → 侧身静止 | 中景，平视 | S04 尾「驼峰静止」 → 本镜首「头刚开始转向镜头」 | **or just one, depending on the type.**<br>或者一个，这取决于种类。 |
| S06 | 0:14.4–0:17.0 | 2.6 | 驼峰顶部（**仅驼峰与厚毛入画**） | 厚毛被热风掀起 → 峰顶一撮长毛摆动 → 圆润饱满的轮廓定住 | 微距 | S05 尾「侧身静止」 → 本镜首「驼峰顶部已入画、厚毛刚被风掀起」 | **These humps are full of fat.**<br>这些驼峰充满了脂肪。 |
| S07 | 0:17.0–0:19.8 | 2.8 | 厚皮毛（**仅皮毛入画**） | 毛层被风吹开一道缝 → 几根浮毛飘走 → 皮毛重新合拢、厚实平整 | 微距 | S06 尾「轮廓定住」 → 本镜首「皮毛已入画、正被风吹开」 | **Camels have thick fur**<br>骆驼有厚厚的皮毛， |
| S08 | 0:19.8–0:23.0 | 3.2 | Cami + 正午烈日（厚毛保暖防晒） | 热风掀起厚毛与峰顶长毛 → 沙面热浪升腾 → 它眯起眼站定不动 | 中景，平视 | S07 尾「皮毛厚实平整」 → 本镜首「它站在沙丘脊上、热风刚起」 | **to keep them warm and protect them from the hot sun during the day.**<br>来保暖，在白天还能保护它们免受烈日的暴晒。 |

### 第三幕 · 沙地上的本事与喝水（4 镜 · 11.8s）

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S09 | 0:23.0–0:25.6 | 2.6 | 宽平脚掌（**仅脚掌与沙地入画**） | 宽大的脚掌压下、摊平在沙上 → 沙粒从脚边挤起 → 脚掌抬起、沙上留下宽圆脚印 | 极微距 | S08 尾「眯眼站定」 → 本镜首「脚掌已入画、正要踩下」 | **Their feet are wide and flat,**<br>它们的脚又宽又平， |
| S10 | 0:25.6–0:28.6 | 3.0 | Cami 全身（轻松走过沙地） | 迈开长腿、脚掌浮在软沙上 → 两峰随步轻晃 → 走出画面左缘 | 全身侧面，跟移 | S09 尾「留下宽圆脚印」 → 本镜首「一条前腿已迈出、脚掌离沙」 | **which helps them walk easily on the sand.**<br>这有助于它们在沙地上轻松行走。 |
| S11 | 0:28.6–0:31.8 | 3.2 | Cami + 辽阔沙海（长时间不喝水） | 沿沙丘脊不停步地走 → 阳光在驼峰上反光 → 继续前行 | 大远景，缓慢左移 | S10 尾「走出画面左缘」 → 本镜首「它已在远处沙丘脊上、正迈步」 | **Camels are known for being able to go without water for a long time.**<br>骆驼以能够长时间不喝水而闻名。 |
| S12 | 0:31.8–0:34.8 | 3.0 | Cami 在水潭边低头喝水 | 长脖子弯下去、嘴贴近水面 → 长长地吞咽、水面荡开圆环 → 抬头离开水面一点、停住 | 中景，平视 | S11 尾「继续前行」 → 本镜首「它已走到水潭边、脖子刚弯下」 | **They can drink a lot of water at once.**<br>它们能够一次性喝很多水。 |

### 第四幕 · 负重长途 · 日落收束（8 镜 · 22.2s）

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S13 | 0:34.8–0:37.6 | 2.8 | Cami（**唯一反向**：喝完水站起、原地转身朝右，背上已系草捆） | 抬头离开水面 → 原地转身、头从左摆到右 → 草捆稳在背上、朝右站定 | 中景，机位固定 | S12 尾「抬头离开水面一点」 → 本镜首「它已站起、身体刚转到一半」 | **Camels are very useful for carrying heavy things**<br>骆驼在搬运重物 |
| S14 | 0:37.6–0:40.6 | 3.0 | Cami 全身（背着草捆走远） | 迈开长腿沿沙丘脊走 → 草捆随步子轻晃 → 走出画面右缘 | 全身侧面，跟移 | S13 尾「朝右站定」 → 本镜首「一条前腿已迈出、正朝右走」 | **and help people travel long distances.**<br>和帮助人们长途旅行方面非常有用。 |
| S15 | 0:40.6–0:43.4 | 2.8 | Cami 全身（在沙丘脊上停下） | 收步停下 → 慢慢低头、长长呼一口气 → 静立不动 | 全身侧面 | S14 尾「走出画面右缘」 → 本镜首「它已停在沙丘脊上、四腿收住」 | *（无字幕 · 风掠过沙脊）* |
| S16 | 0:43.4–0:46.0 | 2.6 | 眼睛与长睫毛（**仅头部入画**） | 长睫毛慢慢眨一次 → 瞳孔在低光里放大一点 → 目光稳稳看向前方 | 特写 | S15 尾「静立不动」 → 本镜首「头部已入画、睫毛正要合上」 | *（无字幕 · 安静的呼吸）* |
| S17 | 0:46.0–0:48.8 | 2.8 | Cami 头颈（回头望绿洲，身体仍朝右） | 长脖子扭向身后 → 长睫毛眨一次 → 停住、头慢慢转回 | 中近景 | S16 尾「目光看向前方」 → 本镜首「脖子刚开始向身后扭」 | *（无字幕 · 远处绿洲的风声）* |
| S18 | 0:48.8–0:51.4 | 2.6 | Cami 全身（屈腿卧下） | 前腿先屈 → 后腿收拢、身体降低 → 平卧在暖沙上 | 全身侧面 | S17 尾「头慢慢转回」 → 本镜首「前腿刚开始弯曲」 | *（无字幕 · 沙粒被压下的轻响）* |
| S19 | 0:51.4–0:54.2 | 2.8 | Cami 卧在暖沙上歇息 | 缓慢呼吸、厚毛一起一伏 → 睫毛半合 → 完全静住 | 中近景，平视 | S18 尾「平卧在暖沙上」 → 本镜首「它已卧定、正缓慢呼吸」 | *（无字幕 · 落日的暖风）* |
| S20 | 0:54.2–0:57.0 | 2.8 | Cami + 整片落日沙漠 | 卧着缓慢呼吸 → 镜头缓慢拉远拉高 → 露出整片金色沙漠与左侧绿洲 | 大远景拉远（收尾） | S19 尾「完全静住」 → 本镜首「它已卧在沙丘脊上、身体静下来」 | *（无字幕 · 日落时的风声）* |

**合计：57.0 秒 / 20 镜**（单镜 2.6–3.2s，均值 2.85s）

---

## 四、知识点覆盖核对（海报全部台词）

| 海报台词（`raw_text`，逐字） | 落点 |
|:---|:---:|
| Camels have a big body and long legs. | **S02–S03** ✅（拆 2 镜） |
| Camels have two humps on their backs or just one, depending on the type. | **S04–S05** ✅（拆 2 镜） |
| These humps are full of fat. | **S06** ✅ |
| Camels have thick fur to keep them warm and protect them from the hot sun during the day. | **S07–S08** ✅（拆 2 镜） |
| Their feet are wide and flat, which helps them walk easily on the sand. | **S09–S10** ✅（拆 2 镜） |
| Camels are known for being able to go without water for a long time. | **S11** ✅ |
| They can drink a lot of water at once. | **S12** ✅ |
| Camels are very useful for carrying heavy things and help people travel long distances. | **S13–S14** ✅（拆 2 镜） |
| *（补充句 1）* Today, let's talk about the camel. | S01 |
| 部位标签 `leg` | **S03** ✅（句子里含 `long legs`） |
| 部位标签 `hump` | **S04 / S06** ✅（句子里含 `humps`） |
| 部位标签 `thick fur` | **S07** ✅（句子里含 `thick fur`） |
| 部位标签 `foot` | **S09** ✅（句子里含 `feet`） |

**8/8 海报句子全覆盖（100%）+ 4/4 部位标签有落点，共 14 条字幕**（S01 为补充句，句式与 page002 / page030 / page031 / page040 的既有开场句同构，全片仅此 1 句补充）；
**无字幕镜 6 个**（S15–S20）；**空镜 0 个**（全片 20 镜都有角色入画）。

> 注 1：五句复合句按 **page030 / page031 / page039 / page040 既有口径**拆成 2 镜，**字幕按句分段、用词逐字不改**，仅加分句标点；中英文各自在同一语义点分段，**中文拼接后与海报中文逐字一致**（`骆驼在搬运重物` + `和帮助人们长途旅行方面非常有用。` = 海报原句），不新增任何词汇。
> 注 2：海报把 `warm` 印成 **`war`**（已把海报原图该行放大 2× 复核，海报本身如此）。本版按 page032 / page034 既有口径**改用正确拼写 `warm`**（只动 `shot08.sub_en` 一个词，画面/时长/中文不动），见 §一 #9。
> 注 3：海报左上的**单峰驼插图、沙漠行走实拍照片、太阳图标、拟人水杯（`DRINK ME`）图标、背货卡通骆驼**都属排版素材，**不进画面**；「或者一个，取决于种类」由**旁白**承担（画面只有这一只双峰驼），「一次喝很多水」由 **S12 的水潭 + 低头喝水**承担。
> 注 4：海报**没有**「骆驼会吐口水」「骆驼的睫毛挡沙」之类的句子，本版也**不新增任何海报外台词**（旧稿里为「驼队 / 烈日 / 停歇 / 心满意足」编造的四镜全部删除）。

---

## 五、情绪曲线

```
辽阔(金色沙漠出场) → 高大(庞大的身躯) → 修长(四条长腿)
  → 特别(背上两个驼峰) → 坦然(只有这一只、取决于种类) → 饱满(驼峰微距)
  → 温暖(厚皮毛微距) → 坚韧(正午烈日下眯眼站定) → 稳重(宽平脚掌踩进沙里)
  → 轻盈(轻松走过沙地) → 耐力(辽阔沙海里不停步地走) → 畅快(水潭边低头喝水)
  → 能干(背起草捆、原地转身) → 远行(背着草捆沿沙丘脊走远)
  → 收步(沙丘脊上停下) → 松弛(长睫毛慢慢眨一次) → 回望(回头看一眼绿洲)
  → 安心(屈腿卧下) → 治愈(卧在暖沙上歇息、夕阳拉远)
```

---

## 六、生成参数

| 项 | 值 |
|:---|:---|
| 风格 | **C · 2D+3D 混合**（动漫造型 + 描边 + 3D 打光材质） |
| 光影块 | `Warm golden desert sunlight with a soft amber glow on the sand, gentle rim light along the shaggy coat, fine dust motes drifting in the warm air.` |
| 角色基准图 | `character/ref.png`（**单角色参考图**：一只 Cami、全身、平背景；不用三视图直接作参考） |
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
no text, no subtitles, no watermark. Warm golden desert sunlight with a soft amber glow on the sand,
gentle rim light along the shaggy coat, fine dust motes drifting in the warm air.
```

### 角色块（全片逐字复用）

```
Cami, a young Bactrian camel: a big sturdy barrel-shaped body, two rounded humps on her back each
topped with a tuft of longer pale fur, a long curved neck, a small head with large dark eyes framed
by long eyelashes, a soft pale snout with small nostrils and a gentle closed mouth, a thick shaggy
sandy-golden coat with warm tan shadows and a lighter belly, four long slender legs with knobbly
knees, and four wide flat padded feet with two broad toes. No collar, no accessories.
```

### 唯一性护栏（由脚本自动追加，逐字复用）

```
EXACTLY ONE character in the entire frame. No second copy of the character, no other animals,
no humans.
```

### 场景块要点（写死方向与道具位置，防跨镜漂移）

```
金色沙漠：远处的一小片绿洲（棕榈 · 水潭）与低垂的太阳恒在画面 LEFT；开阔沙丘与沙丘脊恒在画面 RIGHT。
局部镜（S03 腿 / S06 驼峰 / S07 皮毛 / S09 脚掌）：scene 里写死「其余部位出画、
                   no eyes / no head / no legs / no humps / no tail」。
S05 单峰驼句：画面里**只有这一只双峰驼**，scene 里写明「no second camel, no single-humped camel」。
S12 / S13 绿洲镜：画面里**没有人类、没有第二只动物**（scene 写明 no humans, no other animal）；
                   水潭与「DRINK ME」拟人水杯都是排版素材，杯图标不进画面。
S13 转身镜（**全片唯一反向**）：scene 里写死「身体已转、now FACING RIGHT，短尾朝 LEFT」，
                   并用「喝完水站起来后原地转身」交代方向变化；G3 体检（C6）列为必查项。
S14 / S15 负重镜：草捆自 S13 起系在它背上（道具引入点），scene 写明 no humans, no second camel。
全片无空镜：20 镜都有角色入画，brief.json 里不出现 "guard": false。
```

### 分组与检查点（`references/staged-generation.md`）

| 组 | 命令 | 出口判据 |
|:--:|:---|:---|
| G2 | `python3 skills/kids-english-video/scripts/gen_character.py --brief pages/page042/brief.json --out pages/page042/character` | `turnaround.png` / `expressions.png` / `ref.png` 三张齐（三视图里**必须只有一只双峰驼**，否则先修参考图） |
| G3 | `python3 skills/kids-english-video/scripts/gen_storyboard.py --brief pages/page042/brief.json --out pages/page042/storyboard --jobs 3` + `make_sheet.py` | 20 张 `shotNN.png` + `sheet.png`；**G3 后必停人工复核（C6）**，重点查 **S05 有没有多出一只单峰驼**、**S13 的转身是否画歪或把方向画反**、S03 / S06 / S07 / S09 是否被画成全身、屏幕方向是否左右颠倒 |
| G4 | `gen_clips.py`（**建议独立会话**，2–3 路并行） | 20 段 `clips/shotNN.mp4` |
| G5 | 字幕 / 配音 / 配乐 / 合成 | `final/movie.mp4`；**开工前先定 #9 那个错词** |

---

## 七、待办

- [x] 剧本 v2（本文件，20 镜 / 57.0s）
- [x] `brief.json`（机器交接契约，20 镜、时长精确 57.0）
- [x] 海报 `war` → `warm` 已改（§一 #9，只动 `shot08.sub_en` 一个词）
- [ ] 角色定妆（G2）：Cami 三视图 + 九宫格表情 + 单角色参考图 → 用户确认（检查点 C4 / C5）
- [ ] 分镜图（G3）：20 张首帧 + 分镜板 → **G3 后必停复核（C6）**，**S05 单峰驼 / S13 转身镜列为必查项**
- [ ] 视频片段（G4，另一个会话执行）
- [ ] 字幕 / 配音 / 配乐 / 合成（G5）


---

## 八、G3 迭代记录（分镜重出与 `scene` 改写）

> G3 出图后逐镜体检发现：**凡是 `scene` 里点名角色的「部位特写镜」（眼睛 / 喙 / 爪 / 腿 / 毛），模型一律给全身或近景**——角色块 + 单角色参考图会把模型拉回「完整角色」。把 `scene` 的**主体换成部位/材质本身**（去掉角色名）后，材质类微距稳定通过。下表是本次为过质检所做的改动与结果，`brief.json` 已同步；被接受的镜次记录在 `storyboard/qa.json` 的 `summary.accepted`，原图留底 `storyboard/_prev/`。

| 镜 | 改动 | 原因 | 结果 |
|:--:|:---|:---|:---|
| shot03 / shot07 / shot09 | `scene` 改写为「部位/材质当主体」（`LOW-ANGLE SHOT looking up along four long slender sandy-golden legs…` / `MACRO CLOSE-UP of thick shaggy sandy-golden fur…` / `EXTREME MACRO CLOSE-UP of one broad flat two-toed foot…`），并重出 | 原写法点名角色（`Cami's legs/fur/feet`）时模型一律给全身 | shot07 / shot09 ✅ 通过；**shot03 接受** |
| shot16 | 重出 2 次 | 「眼睛极特写」模型给全身（同上） | **已接受**（`qa.json` 记 `accepted`，原图留底 `storyboard/_prev/`） |
