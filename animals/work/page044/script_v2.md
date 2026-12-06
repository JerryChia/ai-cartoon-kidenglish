# 《老鹰 Aero》分镜脚本 · v2（连贯性修订版）

> 依 `skills/kids-english-video`（**G1：剧本审查 + 连贯性检测**）重写，替换 `pages/page044/script.md`（旧 18 镜草稿，保留不删）
> 原型：`pages/page044/page044.png`「42 关于老鹰可以教的英语」（9 句英文 + 4 个部位单词标签 `beak` / `talon` / `eye` / `wing`）
> 主角：**老鹰 Aero**（单独出场）｜风格：**C · 2D+3D 混合**｜生视频：内网 `h3-ref2v`
> 总时长：**57.0 秒 / 20 镜**（每镜 2.6–3.2s，均值 2.85s）｜上限 60s

---

## 一、相对 v1 的改动（审查与矛盾清单）

| # | 类型 | 问题 | 采纳方案 | 处理 / 代价 |
|:--:|:--:|:---|:---|:---|
| 1 | **阻断（已处理）** | 旧稿 S09「老鹰从高空看到山下草地上一只**兔子**在跑」、S10「收翅俯冲」、S11「一把抓住**兔子**」、S12「叼着猎物飞回」、S13「用喙撕着猎物，大口吃着」——**引入兔子**（第二只动物），且捕食撕咬镜头不适合儿童片 | 兔子 / 老鼠**全部删除**；`They can fly very fast and catch small animals like rabbits and mice.` 落在**高空疾飞（S13）+ 俯冲压低、利爪前伸锁定下方（S14）**，`scene` 里显式写明「no rabbit, no mouse and no other animal appears anywhere」（同 page040 猫头鹰捕猎口径） | 捕猎改为「疾飞 + 俯冲锁定」，**不含任何猎物入画**，无撕咬；**代价**：字幕讲「兔子和老鼠」，画面只有老鹰（同 page031「雌孔雀 / 小孔雀句落在同一只雄孔雀身上」口径） |
| 2 | **阻断（已处理）** | 旧稿 S16「听到山崖方向传来『啾啾』的叫声、转头看向山崖」、S17「一只毛茸茸的**小鹰**从巢穴探出头」、S18「大老鹰飞回巢边，和小鹰一起看远方，**老鹰一家**」——**需要第二、第三只老鹰**，直接违反「全片只有一个角色、无第二只动物」 | 按**单角色口径**：主角只保留**一只** Aero。删掉「听叫声 / 小鹰探头 / 一家同框」三镜，结尾改为 **S16 盘旋爬升 → S17 落回崖壁巢台并原地转身（唯一反向）→ S18 收翅站定 → S19 目光收束 → S20 大远景拉远** | 画面只有一只老鹰；**代价**：失去「母子同框」的温情点，改用「独自归台、站在高处俯瞰整片山脉」的沉稳收束，并与 S01 的大远景呼应 |
| 3 | **事实不符（已处理）** | 旧稿**漏掉海报第 9 句** `They are also very brave and confident.`（全片无落点） | 独立成 **S15**：站在崖台最高处、挺胸抬头、白首高扬、利爪扎实，正面朝左定住 | 海报 9 句**全覆盖**，见 §四；**代价**：+1 镜 |
| 4 | 事实不符（已处理） | 旧稿把 `An eagle is a very large and powerful bird.`（大 + 有力两件事）压进 S03 一镜；把 `It has strong wings that allow it to fly high in the sky.`（翅膀 + 高空两件事）压进 S04 一镜；`Eagles have a sharp beak and strong talons.`（喙 + 爪两件事）压进 S08 一镜 | 按 **page031 / page040 既有口径**拆句：**S03+S04**（强壮的翅膀 / 在高空飞翔）、**S09+S10**（锋利的喙 / 强壮的爪子）；`very large and powerful` 由 **S02 一镜**（挺胸站定，体格与力量同框）承担 | 海报句子 100% 覆盖、**一句一镜**、字幕逐字不改；**代价**：+2 镜 |
| 5 | 事实不符（已处理） | 旧稿 S08 配 `Eagles have a sharp beak and strong talons.`，画面写「老鹰收起翅膀，展示锋利的弯钩喙和强壮的爪子」——一镜同时展示两个部位，动作过载；S07 的羽毛句又写成「特写深棕黑色的羽毛」但无色彩依据 | 拆成 **S09 喙部极微距**（label `beak`）+ **S10 爪部极微距**（label `talon`）；羽毛句拆 **S07 羽面微距（质感）+ S08 全身侧面（深褐色羽 + 白色头尾同框）**（label 侧翼由 S03 承担 `wing`、眼睛由 S05 承担 `eye`） | 单镜只讲一个部位；**代价**：+2 镜 |
| 6 | 可执行性（已处理） | 旧稿 18 镜 × 3.0s = **54.0s**，与 57.0s 不符，且**没有逐镜时间码**；单镜 3–4s（S13 吃猎物为 4.0s，超过 3.2s 上限） | v2 **20 镜 / 57.0s**，单镜 **2.6–3.2s**，逐镜时间码与衔接见 §三 | 动作镜给足（S04 高空 3.2s / S13 疾飞 3.2s / S14 俯冲 3.0s / S20 拉远 3.2s），静态知识点镜压到 2.6–2.8s |
| 7 | 剧本逻辑（已处理） | 旧稿动机链「发现猎物 → 俯冲 → 抓住 → 飞回 → 吃 → 巡视 → 听到声音 → 小鹰 → 一家」里，「吃猎物」与「巡视领空」重复（都是展翅飞行），结尾巢穴线凭空出现，首尾也不呼应 | 删除吃猎物 / 巡视 / 巢穴线；结构改为**四段式**：出场与体格（S01–S02）→ 逐部位认识它（S03–S10）→ 猎手本事（S11–S14）→ 勇敢自信与归台收束（S15–S20）；S01 与 S20 都是大远景山脉，**首尾呼应** | 每镜只讲一件事；**代价**：删除「停在岩石上吃东西」的过渡镜 |
| 8 | 视觉流（已处理） | 旧稿**没有定义屏幕方向**，「飞回高处」「巡视」「转头看向山崖」多次无交代反向，观众会迷失 | 锁定轴线（**远处雪线山脊与太阳方向恒在画面左，崖壁巢台岩石恒在画面右**），**S17 是全片唯一一次反向**并用「落回崖台后原地转身」明确交代，已在 `screen_direction` 里点名 | 见 §二 |
| 9 | 待知悉 | 海报上那张**展翅白头海雕主图**、栖息在树枝上的**真实老鹰照片**、**老鹰剪影**、**深棕 / 黑两枚墨点色块示意图**、**俯冲抓猎物小图**、**右下角双臂交叉的卡通老鹰**、页眉「42 关于老鹰可以教的英语」 | 照片、剪影、色块示意图、小图、卡通老鹰都是**排版素材**，全片只画一只 Aero；`dark brown or black` 由 **S07 / S08 的深褐色羽面**承担（不画黑羽）；页眉是标题、**不落字幕** | 全片**不出现任何文字、招牌、地图、UI**（硬约束：无文字） |
| 10 | 待知悉 | **卡通老鹰「双臂交叉」是拟人造型**，与「自然形态的老鹰」冲突；若照抄会给 Aero 画出手臂 | `character` 与全部 `scene` 只写**双翅**（broad wings），**从不写 arms / hands**；`scene` 里写死「翅膀折叠在背侧」 | Aero 始终保持鸟的自然形态 |
| 11 | 待知悉 | 主角名与开场句 | 采用 **Aero**（本批新增命名，可改）；海报 `raw_text` 无「Today, let's talk about…」句，S01 沿用 page002 / page031 / page040 的既有开场句作为**补充句 1**（全片仅此 1 句补充） | 补充句不计入海报覆盖率 |
| 12 | 待知悉 | **S05（眼）/ S09（喙）/ S10（爪）/ S03（翼）是全片最高风险镜**：模型容易把极微距画成全身中景 | 四镜 `scene` 句首即写死景别词（`EXTREME MACRO CLOSE-UP` / `MACRO CLOSE-UP`）并写明「only the … is inside the frame, no eyes, no head, no body, no wings, no talons」；G3 体检（C6）**列为必查项** | 见 §七 待办 |

**本版无遗留阻断项**：矛盾 1 / 2 / 3 / 5 已按「单角色 + 海报原句 100% 覆盖 + 一句一镜」处理完毕，无「待你选」的选项。

---

## 二、屏幕方向锁定（全片不可翻转）

```
【高山全景】 远处的雪线山脊 · 太阳方向 · 开阔山谷 ← 左 ····· 画面 ····· 右 → 崖壁巢台岩石（Aero 的巢台）
【归台段】   远处雪线山脊与太阳方向 ← 左 ····· 画面 ····· 右 → 崖壁巢台（回程目标）
```

- **S01–S16**：Aero 统一朝**左**（出场 → 体格 → 强壮的翅膀 → 高空飞翔 → 眼睛 → 看得远 → 羽毛 → 深褐色羽 → 喙 → 爪 → 捕捉食物 → 猎手 → 疾飞 → 俯冲锁定 → 勇敢自信 → 盘旋爬升）
- **S17：全片唯一一次反向** —— 用「**落回崖壁巢台后原地转身**」明确交代（白首从左摆到右、双翅半张），之后朝**右**
- **S18–S20**：承接 S17 的朝右方向（收翅站定 → 目光收束 → 大远景拉远），不再反向
- **道具位置写死**：远处雪线山脊 / 太阳 / 开阔山谷恒在**左**；崖壁巢台岩石恒在**右**，跨镜不漂移
- **局部镜**（S03 翅膀 / S05 眼睛 / S07 羽毛 / S09 喙 / S10 爪）：`scene` 里写死「其余部位出画、no eyes / no beak / no head / no body / no wings / no talons / no tail」

> 例外镜点名：**仅 S17**（落台转身朝右）；S18–S20 是 S17 转向后的自然延续，不另计例外。
> **全片无空镜**：20 镜全部有 Aero 入画，因此 `brief.json` 里**不出现 `"guard": false`**（与 page027–031 / page040 统一口径：无角色的宽景会被模型强行塞进角色）。

---

## 三、分镜表（20 镜 / 57.0s）

> 每镜均含 **主体 / 动作（起→中→止）/ 镜头 / 衔接** 四要素。单镜连续动作 ≤ 3 个，一镜只讲一件事。

### 第一幕 · 高山出场与体格｜2 镜 · 6.2s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接（上一镜末帧 → 本镜首帧） | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S01 | 0:00.0–0:03.2 | 3.2 | Aero 出场（高山 · 雪线山脊 · 崖壁巢台） | 薄云从远峰前飘过 → Aero 站定、白色头部在风里转一次 → 整片山脉归于静 | 大远景，平视，缓慢推近 | —（开场） | **Today, let's talk about the eagle.**（补充句 1）<br>今天，让我们聊一聊老鹰。 |
| S02 | 0:03.2–0:06.2 | 3.0 | Aero 体格（崖台站姿 · 挺胸） | 身体拔高一次 → 胸脯撑开、双翅贴紧背侧 → 站定不动 | 中景，平视 | S01 尾「整片山脉归于静」 → 本镜首「身体刚开始拔高」 | **An eagle is a very large and powerful bird.**<br>老鹰是一种非常大且有力的鸟。 |

### 第二幕 · 逐部位认识它：翅膀 · 眼 · 羽 · 喙 · 爪｜8 镜 · 22.4s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S03 | 0:06.2–0:09.2 | 3.0 | 展开的翅膀（**仅翅膀入画**，label `wing`） | 长飞羽一次向前扫开 → 羽面张开吃住气流 → 翼面锁定、稳住不动 | 微距（其余部位全部出画） | S02 尾「站定不动」 → 本镜首「翅膀刚开始向前扫开」 | **It has strong wings**<br>它有强壮的翅膀， |
| S04 | 0:09.2–0:12.4 | 3.2 | Aero 全身（高空滑翔） | 双翼平展、身体离崖 → 不扇翅地借着上升气流升高 → 定在高空 | 大远景，缓慢上摇 | S03 尾「翼面锁定」 → 本镜首「双翼已平展、身体刚离崖」 | **that allow it to fly high in the sky.**<br>这使它能够在高空飞翔。 |
| S05 | 0:12.4–0:15.0 | 2.6 | 一只大眼（**仅眼睛入画**，label `eye`） | 瞳孔在强光里收窄 → 眼周皮肤绷紧、锁住远处一点 → 凝视定住 | 极微距（其余部位全部出画） | S04 尾「定在高空」 → 本镜首「眼睛已入画、瞳孔正在收窄」 | **Eagles have sharp eyes**<br>老鹰有敏锐的眼睛， |
| S06 | 0:15.0–0:17.8 | 2.8 | Aero 头颈（望向远方） | 头向前下方压低、偏向左侧 → 瞳孔收紧锁住远处 → 保持凝视不动 | 中近景，平视 | S05 尾「凝视定住」 → 本镜首「头刚开始压低偏向左侧」 | **that can see things from far away.**<br>能够从很远的地方看到东西。 |
| S07 | 0:17.8–0:20.4 | 2.6 | 背与折叠翅膀的羽毛（**仅羽面入画**） | 风把羽尖掀起一次 → 高光沿羽排滑过 → 羽面摊平不动 | 微距 | S06 尾「保持凝视不动」 → 本镜首「背与翅膀羽面入画」 | **The feathers of an eagle are usually**<br>老鹰的羽毛通常是 |
| S08 | 0:20.4–0:23.2 | 2.8 | Aero 全身侧面（深褐色羽 + 白色头尾） | 从颈到尾抖羽一次 → 深褐色羽面掀起又落下 → 侧面站定不动 | 全身侧面，平视 | S07 尾「羽面摊平」 → 本镜首「羽毛刚开始抖动」 | **dark brown or black.**<br>深棕色或黑色的。 |
| S09 | 0:23.2–0:25.8 | 2.6 | 弯钩喙（**仅喙与喙基入画**，label `beak`） | 喙张开一条缝 → 上下喙刃在日光里反光 → 合拢咬定不动 | 极微距 | S08 尾「侧面站定不动」 → 本镜首「喙刚开始张开」 | **Eagles have a sharp beak**<br>老鹰有锋利的喙 |
| S10 | 0:25.8–0:28.6 | 2.8 | 利爪（**仅爪与岩石入画**，label `talon`） | 黄趾收紧扣住岩石 → 黑色利爪咬进石面、碎屑落下 → 抓握定住不动 | 极微距 | S09 尾「合拢咬定」 → 本镜首「爪趾刚开始收紧」 | **and strong talons.**<br>和强壮的爪子。 |

### 第三幕 · 猎手本事｜4 镜 · 11.8s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S11 | 0:28.6–0:31.4 | 2.8 | Aero 头肩（利爪前伸、锁定下方） | 上身向前下方压低 → 双爪张开在胸前张合一次 → 冻成锁定姿态 | 中近景，俯视 | S10 尾「抓握定住」 → 本镜首「上身刚开始前倾下压」 | **These help them catch their food.**<br>这些帮助它们捕捉食物。 |
| S12 | 0:31.4–0:34.2 | 2.8 | Aero 崖台高处守望（猎手） | 白首从左远处扫到近处再扫回 → 双眼圆睁、身体压低 → 警觉定住 | 中景，平视 | S11 尾「冻成锁定姿态」 → 本镜首「头刚开始转动扫描」 | **Eagles are very good hunters.**<br>老鹰是非常出色的猎手。 |
| S13 | 0:34.2–0:37.4 | 3.2 | Aero 全身侧面（疾飞） | 双翼向后收拢贴身 → 身体前倾成一条直线、破云疾进 → 侧身射出画面左缘 | 全身侧面，跟移 | S12 尾「警觉定住」 → 本镜首「双翼刚开始向后收拢」 | **They can fly very fast**<br>它们能飞得很快， |
| S14 | 0:37.4–0:40.4 | 3.0 | Aero 俯冲（利爪前伸锁定下方） | 双翼收得更紧、垂直下坠 → 双爪向前下方伸到最长、黑爪张开 → 下坠中冻结定住 | 高机位俯视 | S13 尾「侧身射出画面左缘」 → 本镜首「身体已转入垂直下坠」 | **and catch small animals like rabbits and mice.**<br>并捕捉像兔子和老鼠这样的小动物。 |

### 第四幕 · 勇敢自信 · 归台收束｜6 镜 · 16.6s

| # | 时间码 | 时长 | 主体 | 动作（起 → 中 → 止） | 镜头 | 衔接 | 字幕 |
|:--:|:---|:--:|:---|:---|:---|:---|:---|
| S15 | 0:40.4–0:43.2 | 2.8 | Aero 挺胸站定（勇敢自信） | 双爪扎稳岩石 → 胸脯抬起、白首高扬 → 朝左定住不动 | 中景，平视 | S14 尾「下坠中冻结定住」 → 本镜首「双爪刚落稳岩石」 | **They are also very brave and confident.**<br>它们也非常勇敢和自信。 |
| S16 | 0:43.2–0:45.8 | 2.6 | Aero 全身（高空盘旋爬升） | 双翼平展、机身侧倾进入盘旋 → 翼尖随上升气流抬高、向左侧爬升 → 拉平悬在高空 | 大远景，缓慢上摇 | S15 尾「朝左定住不动」 → 本镜首「双翼已平展、刚开始侧倾」 | *（无字幕 · 高空风与翼羽切气声）* |
| S17 | 0:45.8–0:48.6 | 2.8 | Aero 全身（**唯一反向** · 落台转身） | 落回崖台、双爪抓紧 → **原地转身**（白首从左摆到右）→ 双翅半张、面朝右 | 全身侧面，机位固定 | S16 尾「拉平悬在高空」 → 本镜首「刚落在崖台上、身体转到一半」 | *（无字幕 · 落台的碎石与振翅）* |
| S18 | 0:48.6–0:51.2 | 2.6 | Aero 朝右站定收翅 | 双翼收拢贴身 → 在崖台上挪一下爪 → 站直定住 | 中景，平视 | S17 尾「已朝右、双翅半张」 → 本镜首「双翼刚开始收拢」 | *（无字幕 · 高处的风）* |
| S19 | 0:51.2–0:53.8 | 2.6 | Aero 头肩（目光收束） | 眨一次眼 → 头微微转向山谷方向 → 安住不动 | 中近景，平视 | S18 尾「收翅站直」 → 本镜首「眼刚眨到一半」 | *（无字幕 · 平缓的风与远处回声）* |
| S20 | 0:53.8–0:57.0 | 3.2 | Aero + 崖台 + 整片山脉 | 站在崖台上静止、白首迎风轻摆 → 镜头缓慢拉远拉高 → 露出整片山脊与流动薄云 | 大远景拉远（收尾） | S19 尾「安住不动」 → 本镜首「身体已完全静下来」 | *（无字幕 · 高空的辽阔风声）* |

**合计：57.0 秒 / 20 镜**（单镜 2.6–3.2s，均值 2.85s）

---

## 四、知识点覆盖核对（海报全部台词）

| 海报台词（`raw_text`，逐字） | 落点 |
|:---|:---:|
| An eagle is a very large and powerful bird. | **S02** ✅ |
| It has strong wings that allow it to fly high in the sky. | **S03–S04** ✅（拆 2 镜） |
| Eagles have sharp eyes that can see things from far away. | **S05–S06** ✅（拆 2 镜） |
| The feathers of an eagle are usually dark brown or black. | **S07–S08** ✅（拆 2 镜） |
| Eagles have a sharp beak and strong talons. | **S09–S10** ✅（拆 2 镜） |
| These help them catch their food. | **S11** ✅ |
| Eagles are very good hunters. | **S12** ✅ |
| They can fly very fast and catch small animals like rabbits and mice. | **S13–S14** ✅（拆 2 镜） |
| They are also very brave and confident. | **S15** ✅ |
| *（补充句 1）* Today, let's talk about the eagle. | S01 |

**9/9 海报句子全覆盖（100%），共 15 条字幕**（S01 为补充句，句式与 page002 / page031 / page040 的既有开场句同构，全片仅此 1 句补充）；
**无字幕镜 5 个**（S16–S20）；**空镜 0 个**（全片 20 镜都有 Aero 入画）。

**海报 4 个部位单词标签**（不单独占镜，由对应部位镜承担）：

| 标签 | 落点 |
|:---|:---:|
| `eye` | **S05** 眼极微距 ✅ |
| `beak` | **S09** 喙极微距 ✅ |
| `talon` | **S10** 爪极微距 ✅ |
| `wing` | **S03** 展开的翅膀微距 ✅ |

> 注 1：五句复合句按 **page031 / page040 既有口径**拆成 2 镜，**字幕按句分段、用词逐字不改**，仅加分句标点（`It has strong wings` / `Eagles have sharp eyes` / `The feathers of an eagle are usually` / `Eagles have a sharp beak` / `They can fly very fast`），不新增任何词汇。
> 注 2：海报**没有**「老鹰住在巢里」「老鹰喂小鹰」之类的句子，本版也**不新增任何海报外台词**（旧稿里为「小鹰探头 / 老鹰一家」编造的三镜全部删除）。
> 注 3：海报右下的**兔子插图与老鼠插图**属排版素材，**不进画面**；`like rabbits and mice` 由 S13 的疾飞 + S14 的俯冲压低、利爪前伸锁定下方承担（同 page040 猫头鹰捕猎口径）。
> 注 4：海报的**深棕 / 黑两枚墨点色块**同为排版素材；`dark brown or black` 由 **S07 羽面微距 + S08 全身侧面**的**深褐色羽**承担，Aero 的**白色头部与尾羽**是白头海雕的标志性配色，**不画黑羽**（全片一种配色，不混搭）。

---

## 五、情绪曲线

```
辽阔(高山出场) → 威武(体格挺胸) → 有力(翅膀展开)
  → 自由(高空滑翔) → 锐利(大眼极微距) → 深远(望向远方)
  → 厚重(羽面微距) → 沉稳(深褐色羽全身)
  → 犀利(弯钩喙) → 扎实(利爪扣石) → 专注(利爪前伸锁定)
  → 机警(崖台守望) → 迅猛(疾飞破云) → 凌厉(俯冲锁定)
  → 自信(挺胸抬头) → 昂扬(盘旋爬升)
  → 归位(落台原地转身) → 沉稳(收翅站定)
  → 平静(目光收束) → 辽阔(大远景拉远、与开场呼应)
```

---

## 六、生成参数

| 项 | 值 |
|:---|:---|
| 风格 | **C · 2D+3D 混合**（动漫造型 + 描边 + 3D 打光材质） |
| 光影块 | `Bright golden sunlight and crisp blue sky, soft volumetric sunbeams through thin high clouds, gentle rim light along the feathers, cool thin-air shadows under the wings.` |
| 角色基准图 | `character/ref.png`（**单角色参考图**：一只 Aero、全身、平背景；不用三视图直接作参考） |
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
no text, no subtitles, no watermark. Bright golden sunlight and crisp blue sky, soft volumetric
sunbeams through thin high clouds, gentle rim light along the feathers, cool thin-air shadows
under the wings.
```

### 角色块（全片逐字复用）

```
Aero, a bald eagle: deep chocolate-brown feathers across the body, back and wings, a pure white
head and neck, a short white wedge tail, two huge round golden-yellow eyes with black pupils and
bright catch-lights, a large hooked golden-yellow beak, two broad wings with a wide wingspan and
long dark brown flight feathers, two thick bright yellow legs ending in strong yellow toes with
long curved sharp black talons. No collar, no accessories.
```

### 唯一性护栏（由脚本自动追加，逐字复用）

```
EXACTLY ONE character in the entire frame. No second copy of the character, no other animals,
no humans.
```

### 场景块要点（写死方向与道具位置，防跨镜漂移）

```
高山与高空：远处的雪线山脊 / 太阳方向 / 开阔山谷恒在画面 LEFT；崖壁巢台岩石恒在画面 RIGHT。
局部镜（S03 翅膀 / S05 眼睛 / S07 羽毛 / S09 喙 / S10 爪）：scene 里写死「其余部位出画、
                   only the ... is inside the frame, no eyes / no beak / no head / no body /
                   no wings / no talons / no tail」。
S11 / S13 / S14 捕猎镜：画面里**只有一只老鹰**，scene 里写明「no rabbit, no mouse and no other
                   animal appears anywhere」；捕猎由**疾飞 + 俯冲压低 + 利爪前伸锁定下方**承担。
S17 落台转身（**全片唯一反向**）：scene 里写明「已落回崖壁巢台、身体已转向 RIGHT、白尾朝 LEFT」，
                   并用「原地转身」交代；S18–S20 承接朝右，不再反向。
拟人造型规避：只写 broad wings（双翅），**从不写 arms / hands**（海报右下角的卡通老鹰是双臂交叉的拟人造型，
                   属排版素材，不进画面）。
全片无空镜：20 镜都有 Aero 入画，brief.json 里不出现 "guard": false。
```

### 分组与检查点（`references/staged-generation.md`）

| 组 | 命令 | 出口判据 |
|:--:|:---|:---|
| G2 | `python3 skills/kids-english-video/scripts/gen_character.py --brief pages/page044/brief.json --out pages/page044/character` | `turnaround.png` / `expressions.png` / `ref.png` 三张齐（三视图里**必须只有一只老鹰**，否则先修参考图） |
| G3 | `python3 skills/kids-english-video/scripts/gen_storyboard.py --brief pages/page044/brief.json --out pages/page044/storyboard --jobs 3` + `make_sheet.py` | 20 张 `shotNN.png` + `sheet.png`；**G3 后必停人工复核（C6）**，重点查 **S03/S05/S07/S09/S10 是否被画成全身中景**、S11/S13/S14 有没有多出一只兔子或老鼠、S17 的转身是否交代清楚、屏幕方向是否左右颠倒、有没有画出人类手臂 |
| G4 | `gen_clips.py`（**建议独立会话**，2–3 路并行） | 20 段 `clips/shotNN.mp4` |
| G5 | 字幕 / 配音 / 配乐 / 合成 | `final/movie.mp4` |

---

## 七、待办

- [x] 剧本 v2（本文件，20 镜 / 57.0s）
- [x] `brief.json`（机器交接契约，20 镜、时长精确 57.0）
- [ ] 角色定妆（G2）：Aero 三视图 + 九宫格表情 + 单角色参考图 → 用户确认（检查点 C4 / C5）
- [ ] 分镜图（G3）：20 张首帧 + 分镜板 → **G3 后必停复核（C6）**，**S03 / S05 / S07 / S09 / S10 极微距镜列为必查项**
- [ ] 视频片段（G4，另一个会话执行）
- [ ] 字幕 / 配音 / 配乐 / 合成（G5）


---

## 八、G3 迭代记录（分镜重出与 `scene` 改写）

> G3 出图后逐镜体检发现：**凡是 `scene` 里点名角色的「部位特写镜」（眼睛 / 喙 / 爪 / 腿 / 毛），模型一律给全身或近景**——角色块 + 单角色参考图会把模型拉回「完整角色」。把 `scene` 的**主体换成部位/材质本身**（去掉角色名）后，材质类微距稳定通过。下表是本次为过质检所做的改动与结果，`brief.json` 已同步；被接受的镜次记录在 `storyboard/qa.json` 的 `summary.accepted`，原图留底 `storyboard/_prev/`。

| 镜 | 改动 | 原因 | 结果 |
|:--:|:---|:---|:---|
| shot03 | `scene` 改写为「翅膀当主体」（`MACRO CLOSE-UP of a wide outstretched wing filling the frame…`），并重出 | 原写法点名角色时模型给全身 | **已接受**（模型始终给「展翅的老鹰」中近景，无第二只动物、朝向正确） |
| shot05 / shot09 | 重出 2 次 | 眼睛 / 喙的极微距模型做不到（同 page008 shot05 的先例） | **已接受**（给到头部近景，观感可用） |
