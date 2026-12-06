# 踩坑清单

按流水线顺序排列。每条都是实际踩过的。

---

## 生图阶段

### 1. 参考图里有多只角色 → 画面里复制出多只角色
**现象**：角色三视图（4 个视图并排）作参考图出分镜，模型照抄，画面里出现 2–4 只同样的角色。
**修复**：角色确认后**另生成一张"单角色参考图"**（一只、全身、平背景），后续所有分镜统一用它。prompt 里再加 `EXACTLY ONE ... in the entire frame` 护栏。
**注意**：即使护栏加了也可能偶发，**出图后必须逐张自查**。

### 2. 屏幕方向跑反
**现象**：相邻两镜的窗户/光源/角色朝向左右颠倒，观众瞬间迷失。
**修复**：
- 根因是 prompt 里没有写死方向 → 在场景块里明确 `on the LEFT side of the frame` / `faces LEFT`
- 已出图但方向反了 → **直接镜像翻转**（`PIL.Image.transpose(FLIP_LEFT_RIGHT)`）。卡通画面无文字，翻转零成本
- 翻转前先**确认原图到底是哪边**，别凭缩略图猜（很容易看反，翻两次回到原点）

### 3. 姿态没到位
**现象**："鼻子贴玻璃"变成了"站在窗前抬头"。
**判断**：如果这一镜不是叙事关键帧，**接受**；如果是，重出并把动作写得更具体（"whiskers bending slightly against the glass, nose twitching"）。
**原则**：不要在非关键镜上无限重试，性价比低。

### 4. 角色在镜头间"漂移"
**现象**：同一场景的篮子/道具位置每镜都不同。
**修复**：轻微漂移可接受；明显的要在场景块里把道具的相对位置写死。

---

## 生视频阶段

### 5. "下一镜首帧当本镜尾帧"做双图锚定 → 拖出变形
**现象**：用 `images=[首帧, 下一镜首帧]` 锚定，硬切场景时模型把下一镜的构图"推拉"进本镜，产生怪异变形。
**结论**：**收益不明显，风险明显。用单首帧 + 运动描述更稳。**
**动势见机靠的是**：(a) 运动 prompt 写到正确的终止姿态，(b) 下一镜首帧从该姿态起手，(c) 屏幕方向一致——而不是靠尾帧锚定。

### 6. 单段生成很慢，且并行会排队
**现象**：单段 2–10 分钟；开 3 路并行后每段反而更慢。
**做法**：放后台跑；分 2–3 组并行即可；脚本要能跳过已存在的产物，失败可单段重跑。

### 7. 请求时长与实际时长不一致
**现象**：请求 4s 实际返回 ~4.46s（107 帧 @24fps）。
**做法**：请求 `ceil(目标时长)` 秒，合成时 `trim` 到目标时长。每镜留 0.2–0.4s 余量，别请求得比目标短。

### 8. 模型自行"加戏"
**现象**：旁白讲"它们大部分时间都在睡觉"，画面里猫却睁着眼；或凭空多出一只猫。
**做法**：**每段生成后抽 3 帧（首/中/尾）拼板复查全部片段**，一次性发现问题再批量重出，比逐段看省时间。

### 39. 中文 `motion` 会被生视频模型**当字幕烧进画面**
`motion` 写成中文散文时，模型会把整句渲染成**画面底部的字幕**，直接违反风格块里的
`No text, no subtitles, no watermark`。实测三例，均在 2–3 个时间点抽帧确认整段存在：

| 页/镜 | 烧进画面的字 | 对应 motion 原文 |
|:--|:--|:--|
| page084 S17 | `医护人员把病人抬上救护车驶向医院` | `医护人员把病人抬上救护车，救护车驶向医院。镜头轻微推进或横移…` |
| page090 S14 | `水泥用来修一条新路咯` | 该镜中文 motion |
| page092 S09 | `天刚亮已经开着Q出发` | `画面Q版展示，天刚亮，司机已经开着垃圾车出发。…` |

page092 那例连 `画面Q版展示` 里的 **"Q" 都被当字面文字画了出来**，可见模型确实在"读" motion。
服务器侧 84 页里 14 页曾用中文 motion（page060/061/070/083–091/101/102），英文 motion 的页面一次都没出现烧录；
page070 是中文 motion 却干净 —— 是概率风险，不是必然。**2026-10-19 起 page080–102 的 brief 已全部英文化。**

**修复**：`motion` 一律英文。**开工前就该拦** —— `gen_clips.py` 已加前置校验：扫描即将生成的镜次，
`motion` 含 CJK 就**警告并列出镜号**后继续（老页面还能重跑）；`--strict-motion`（`run_stage.sh` 可透传）
则直接报错退出，**新页面建议开着跑**，别等跑完 2 小时才发现整批带字幕。
自查也能一行搞定：扫全部 `brief.json` 的 `motion` 字段找 CJK。

### 40. `guard=true` 的镜次若 motion 不提主角，主角会被**挤出画外**
车辆页（page083–089）的 `motion` 是模板串，如 page088 S01：
`一辆黄色推土机立在工地。镜头轻微推进或横移，结束时保持部件/车辆清晰。`
—— **整句只讲车辆，一个字没提男孩**。模型照"推进 / 横移对准车辆"执行，就把画面右侧的主角挤出画外。
7 页车辆页里 **5 页的 S01 丢了主角**（084/086/087/088/089），而对照分镜首帧，男孩都好好站在右侧
（纯 G4 丢的，不是分镜的问题）。同一批里 page083/085 的 S01 没丢，说明是概率性的。

**修复**：`guard=true` 的镜次在 motion 里**显式钉住主角**——
`The six-year-old boy in the yellow shirt and blue overalls stays fully visible on the RIGHT side of the frame.`
注意这**不能只靠护栏**：护栏（`EXACTLY ONE character…`）只说"画面里恰好一个角色"，
既不说角色长什么样、也不说角色该在哪，而 clip 的 prompt 里连 `character` 块都没有
（`gen_storyboard.py` 有、`gen_clips.py` 没有，这是个缺口）。

### 41. 空镜 motion 里写 "no hands" / "adult cuts" 反而**召唤出对应主体**
空镜（`guard=false`）想表达"不要出现手"，写成
`An adult outside the frame carefully cuts one slice; the shot avoids showing hands…`
结果模型**画出一只握刀的手**（page048 S07，重出两次一次比一次糟：手从一只变两只）；
page050 S07 写 `An offscreen adult finishes peeling and sets the knife aside.` 同样画出削皮的手。

**修复**：改成**纯静物 + 正向限定**，彻底不出现"人 / 手 / 切 / 削"这些词：
`Still-life shot on the wooden table: the halved watermelon rests perfectly still while one thin slice slowly tilts… Nothing else appears at any moment - no person, no child, no hand, no arm, no face, no animal, no glow…`
改完一次过。**通用教训**：否定式里的名词照样会被模型当主体；空镜优先写"画面里**只有** X"，
并把这句否定放进 `scene`（`gen_storyboard.py` 会用）。

### 42. 比喻式动作描写 → 凭空多出第二只生物
"her old striped skin is slipping back off her head and shoulders **like a tiny pale jacket**"（蜕皮镜）
被模型理解成第二个生物，画出**一只绿头小鸭子**陪在毛虫旁边（page032 S07）。

**修复**：改成**静态、单一主体**的写法 —— "她自己的旧皮在叶子上堆成一小堆"，并显式声明画面里只有一个生物。
同类触发词：`sliding back`、`peeling`、`a second layer`、`like a …` 的比喻。

### 21. 唯一性护栏把角色强塞进"空镜"
**现象**：明明写的是"窝里三只没孵化的蛋、画面内没有任何动物"（蛋出现裂缝 / 道具特写 / 纯环境空景），
出图却每张都站着主角——因为 prompt 里的 `EXACTLY ONE character in the entire frame` 在**要求**画面里必须有一个角色。
更糟的是叙事被破坏：小鸡在"破壳"之前就已经站在窝边了。
**修复**：这类镜头在 `brief.json` 里写 `"guard": false`。脚本会**同时去掉护栏与角色块**（只去护栏没用，
角色块照样会把角色画出来），prompt 退化为 `{风格块} {scene}`，并在 `scene` 里显式写"画面内没有任何动物"。
**判据**：这一镜需要观众看见的东西里**没有主角** → 就是空镜 → `guard: false`。
**注意**：空镜的首帧图**不参与角色一致性锚定**（没有角色可锚），所以只在"蛋 / 道具 / 环境"这类镜头使用，不要滥用。

### 36. 空镜会被**风格块**逼出角色（小仙子 / 第二只生物）
**现象**：风格块里有 `Character designed like 2D anime: … big expressive eyes`。空镜（`guard: false`）既没有唯一性护栏、
也没有角色块，模型就**自己造一个角色**来满足风格：卵簇 / 蛹旁边凭空出现"绿衣小仙子 / 小孩"
（page034 S04/S11/S12 各重出 3 轮都如此；page032 S02 出过一个拿叶子的仙子）。

**修复**：空镜换一套**去掉角色化措辞**的风格变体，并把否定写进 `scene`：
`Stylised 3D nature render with clean shapes, soft 3D shadows, high saturation …` +
`This is a still-life nature shot of a plant only: no character, no child, no fairy, no person, no animal, no creature of any kind.`
换风格块后一次过，且与相邻的写实植物镜观感一致。

**注意**：这种镜的首帧是**手工用变体风格块**生成的，直接重跑 `gen_storyboard.py` 仍会用默认风格块、**会复发** ——
重跑后要把该镜首帧换回手工版。

### 37. 极特写做不到 → 裁切 + 网关超分，比反复重出省得多
**现象**：模型做不出"只有喙 / 只有胳膊 / 只有触角"的紧裁切（见 #23），page031 S03、page035 S04 各重出 3 轮
（含换 seed、去参考图）全是全身。

**兜底办法**：
1. 取那张全身图，按 16:9 裁出目标部位（如 `(40,205,470,447)`）；
2. 走网关 `vosr-2.0` 超分：`POST /v1/images?upstream=imagery`，body
   `{"model":"vosr-2.0","images":[data_uri],"n":1,"response_format":"b64_json"}` ——
   **不能带 `aspect_ratio` / `size_tier`**（模型输出尺寸跟随输入，带了直接 400）；轮询用 `?upstream=imagery&model=vosr-2.0`；
3. 输出 = 输入 × 2（560×315 → 1120×630），再 LANCZOS 放到 1344×768 作为首帧。

因为是**同一张图裁出来的**，角色与全片 100% 一致。裁切时**别把脸 / 头带进来**：page035 S04 第一刀带了点脸颊，
体检立刻判"画面内容与剧本明显不符"，收紧裁切后才过。

### 38. 非哺乳动物角色的表情图别用"耳朵"措辞
`gen_character.py` 的九宫格表情 prompt 里有 `ears forward / ears drooping / ears fully upright`。
给蝴蝶用的时候，第 4、5、9 格直接长出了**哺乳动物的耳朵**（page032/033/034 的 3×3 里出现了"兔子"）。

**修复**：昆虫类角色把这三处换成 `antennae angled forward / antennae drooping / antennae fully upright`，
并在 prompt 里补一句 `The character is an insect: it has NO ears and no mammal features - the only head appendages are the two thin antennae.`
三页重出后正常。**通用教训**：表情模板是按哺乳动物写的，非哺乳动物（鸟 / 昆虫 / 鱼）都要过一遍用词。

---

## 字幕/音频阶段

### 9. ffmpeg 没有 libass / drawtext
**现象**：`subtitles` / `drawtext` 滤镜不可用，字幕烧不进去。
**修复**：用 PIL 渲**透明 PNG**（白粗体 + 黑描边，英文在上中文在下），再 `overlay=0:0`。
**顺带**：没有 libass **不影响**做软字幕 —— `.ass` 转 `mov_text` 塞进 mp4、或直接 `-c:s copy` 塞进 mkv，都不需要 libass（只要 muxer/encoder，标准构建都有）。"能不能烧录"和"能不能外挂"是两件事。

### 10. 字幕字体与样式
样式参数**只写一处**：`scripts/subtitle_style.py`（字体 / 字号 / 描边 / 位置），
烧录版 `make_subs.py` 和软字幕版 `build_video.py` 都从它读，不要各写一份。

- 英文：`/System/Library/Fonts/HelveticaNeue.ttc`（index=1 为粗体），字号 = 画面宽 × 0.030
- 中文：`/System/Library/Fonts/Supplemental/Songti.ttc`（index=1 为粗体），字号 = 画面宽 × 0.024
- 描边：`stroke_width` 5（英）/ 4（中），`stroke_fill=(0,0,0,255)`；ASS 里对应 `Outline=5/4`
- 位置：英文行顶边 = 画面高 − 高×0.172，中文行再下移 高×0.075
- **软字幕的 ASS 字号要额外补偿**，见下面第 22 条（`ASS_EN_SIZE_BOOST` / `ASS_CN_SIZE_BOOST`）

### 11. 无配音镜的音频轨
**做法**：无配音的镜头用 `anullsrc` 生成等长静音轨，保证 concat 时每段都有音视频轨，避免拼接错位。

### 12. 音量检查
合成后跑一次 `volumedetect`：`mean_volume` 约 -20dB、`max_volume` 不低于 -2dB 即健康；`max_volume` 接近 0dB 说明削波。
BGM 增益约 0.16，压在人声之下。

### 16. 视频"打开未播放时是黑屏" → 不是首帧黑，是播放器没东西可画
**现象**：用户反馈"视频一打开是黑的，是不是第一帧是黑的"。
**先验证**：抽第 0 帧算平均亮度（本项目成片首帧 mean=91.6/255，纯黑像素仅 1.6% 的暗部）→ **首帧是正常亮画面**。
**真正原因（两个，都要修）**：
1. `<video>` 默认 `preload="metadata"`，浏览器只拉元数据**不解码首帧**；没有 `poster` 属性时那块区域就是黑的，直到点播放。
   → 给每个 `<video>` 加 `poster`（用 `ffmpeg -i x.mp4 -frames:v 1 -q:v 4 x.jpg` 导首帧）。
2. mp4 的 `moov` atom 写在**文件末尾**（非 faststart）→ 浏览器要下完整个文件才拿得到索引，黑屏更久。
   → 输出时加 `-movflags +faststart`；已有的文件可无损重封装：`ffmpeg -i a.mp4 -c copy -movflags +faststart b.mp4 && mv b.mp4 a.mp4`。
**检查方法**：`grep -abo moov x.mp4 | head -1` —— 偏移几十字节 = 正常；偏移接近文件大小 = 在末尾。

### 21. 字幕只出烧录版 → 二次创作改不动
**现象**：字幕烧进画面后，想改一句台词就得整片重合成；想把片子剪进别的项目，字幕抠不掉。
**做法**：`build_video.py` 一次出两份 —— `final/movie.mp4`（烧录，发行用）+ `final/movie.mkv`（内封 ASS 软字幕，可开关、可替换）。
软字幕源 `subs/movie.ass` 是纯文本，由脚本按**实际成片时长**生成，改台词重跑合成即可，不用手改时间码。
**别踩**：`mov_text`（mp4 内封字幕）不支持描边、中文字体也由系统定，观感明显弱于烧录版；要保样式就用 **mkv + ASS**。

### 22. 软字幕比烧录版"又小又偏左" → ASS 字号要按播放器侧补偿
**现象**：mkv 里内封的 ASS，字幕看起来比 `movie.mp4` 的烧录字幕**小一圈、而且整体偏左**（英文尤其明显）。
**原因**：烧录版用 PIL 按字体文件直接渲；软字幕版由播放器（libass）渲，两边拿到的**字面不是同一个**：
- 英文：libass 在本机（CoreText 字体提供器）解析不到 `Helvetica Neue`，**静默回退**到系统默认字体，字面窄约 **16%**；
- 中文：`Songti SC` 能命中，但字面也窄约 **5~8%**。
字变窄 + 居中用的 x 还是按 PIL 宽度算的 → 又小又偏左。

**修复**：只放大 ASS 的 `Fontsize`，按实测比值补偿（在 `subtitle_style.py` 里）：
```python
ASS_EN_SIZE_BOOST = 1.20    # 40 -> 48
ASS_CN_SIZE_BOOST = 1.0625  # 32 -> 34
```
`build_video.py` 写 Style 行时用 `st.ass_en_size(w)` / `st.ass_cn_size(w)`，
但**居中用的 x 仍按烧录版字号量宽** —— 补偿后 libass 的实际渲染宽度≈PIL 宽度，于是两者视觉居中一致。
`make_subs.py`（烧录版）**不用**这两个系数，所以烧录版一个像素都不会变。

**描边不要跟着放大**：实测 libass 的 `Outline` **不随 Fontsize 缩放**（size 40 和 48 用同一 `Outline=5`，描边都是 5~6px），
所以保持 `Outline=5/4` 正好和烧录版的 `stroke_width=5/4` 对齐。

**验证方法**（不需要肉眼看）：把 ASS 铺在纯黑底视频上，用 mpv 编码模式过一遍 libass，再抽帧量每句的墨迹宽与中心 x：
```bash
mpv --no-config --no-audio --sid=1 -o out.mkv --ovc=ffv1 in.mkv   # 编码模式才会经 libass 烧字幕
```
对齐后的实测值：EN 实渲宽/设计宽 ≈ 1.00（±1.6%）、居中偏差 ≤ ±5px；CN ≈ 0.96~1.03、偏差 ≤ ±5px。
补偿前：EN ≈ 0.84、偏差 −20~−73px。

**顺带**：`make_subs.py` 的拉丁文字测量在不同次运行间会有 **±1~3px 的抖动**（CJK 不抖）。
所以别拿"重跑一遍 PNG 是否逐字节一致"当回归判据；要验回归就用**现有的** `subs/*.png` 重跑 `build_video.py`，看 `movie.mp4` 的 md5 是否不变。

### 29. 字幕按"整镜"铺 → 配音顺延后字幕与声音不同步
**现象**：flow 模式下配音会顺延（上一句没念完就把下一句往后推），声音漂进了后面的镜头；
字幕却仍按"每镜铺满整镜"出 —— **字幕早于声音出现**（顺延 0.70s 就早 0.70s），
配音越过镜尾继续念时**字幕又提前消失**（P004 shot18 是 5.06s 长句，字幕到镜尾 51.44s 就没了，声音念到 53.76s）。
**修复**：字幕窗口 = 整镜窗口**整体后移「该句顺延量」**，右端再**伸到配音念完**；
挪过去撞上下一句字幕（后面有文字冲突）就在下一句字幕开头停住，同一时刻屏幕上只有一处字幕。
没顺延、也没越过镜尾的句子窗口逐帧不变。实现只有一处：`build_video.sub_windows()`，
烧录版与 ASS 共用同一份窗口；跨镜的句子在前后两段各叠自己那一段（`overlay=...:enable='between(t,a,b)'`）。
**验证方法**（不用肉眼看）：mp4（烧录）与 mkv（未烧录底片）**同一时刻抽帧相减**，差值区域就是字幕覆盖区，
再拿各 `subs/shotNN.png` 的文字蒙版算 IoU 取最大 → 就知道这一帧显示的是哪句。
**教训**：时间轴有多个消费者（画面 / 配音 / 烧录字幕 / 软字幕）时，每个消费者都要从**同一份排布**推导自己的时间；
"字幕铺满整镜"这种隐式约定，在配音开始顺延的那天就已经过期了。
变化清单：`python3 scripts/report_subtitle_sync.py` → `<分类>/work/_audit/subtitle_sync.md`。

### 33. 固定字号渲染长字幕 → 左右两端被切
**现象**：英文字幕按**固定字号单行居中**渲染（`en_size(w)`），既没有自动缩小、也不换行。
句子一长（约 45 个字符以上）宽度就超过画面，**首尾两端被画布裁掉** —— 观众看到的是
`…cut open a papaya, you'll see the inside is full of small black seeds in t…` 这种半截句。
实测全库 1433 句里有 **41 句**英文行宽 ≥ 1344px（画面宽），最长 1718px（page078 shot09），
分布 29 页；**抽帧/复查板很难发现**（只有贴着左右边缘才看得出来），是抽帧时偶然发现的。

**修复**：`subtitle_style.fit_en_size()` —— 基准字号量宽超过 `EN_MAX_WIDTH_RATIO`（0.98 × 画面宽）
就等比缩字号，下限 `EN_MIN_SIZE_RATIO`（0.6 × 基准）；**不超宽的行一个像素都不变**
（实测：无超宽句的页重渲染后 PNG、ASS、mp4 全部逐字节一致）。
选缩字号而不是折两行：纵向位置（`base_y` / `cn_y`）是按单行排的，折两行会压到中文行。
烧录版（`make_subs.py`）与软字幕版（`build_video.write_ass` 的 `\fs` 覆盖）共用同一套阈值。

**验证方法**（不用肉眼看）：`python3 scripts/check_subs_fit.py --root <分类>/work --report <分类>/work/_audit/subs_fit.md`
—— 量每张字幕 PNG 的 alpha 墨迹边界，触到 `x=0` / `x=w-1` 即被切，退出码非 0 就是没过；
再抽一帧与 PNG 白字芯对比确认烧录一致。
判定"这版 PNG 是不是当年那一版"也用同一招：白字芯范围与成片里烧录的字逐像素吻合才算原版
（不同机器渲染同一字体也会差 2px，page001–004 就是这样）。

**教训**：字幕渲染里"**宽度**"是个隐式约束 —— 验收只查了"有没有字幕""时间对不对"，
没查"整行放不放得下"。单行居中 + 固定字号 = 任何超长句都会静默被裁。

---

## 配音（TTS）阶段

TTS 的完整逻辑与坑见 `references/tts-voice.md`，最贵的三条摘录：

### 17. 参考音超过 12s → 每句开头被"续写"
F5-TTS 会截断超长参考音频却沿用完整 `ref_text`，于是把参考末句续写进每一句开头（实测整片变 "I see open water. …"，57s → 60.8s）。
**修复**：参考音严格 ≤ 12s，裁完只跑一句确认无泄漏。

### 18. 不 ASR 回听就交付 → 漏读读错词被放过
TTS 的典型失败不是难听，而是读错词（The→A、and→in、They→It、cat→cap）。中英混排时肉耳很容易放过。
**修复**：`asr_check.py` 做词级比对，**只信 ASR + 人工复核差异项**。

### 19. 配音 wav 超时 → 整片时长超标
`build_video.py` 里 `need = wav + 0.30 + 0.20`，超了就拉长该镜。
**修复**：开工前算出每句上限（`wav + 0.5 ≤ 目标时长`），合成时 `--fit --retries`，超标的重录而不是硬变速。

### 20. 个别词读错就重录全片
**修复**：换参考音**只重录那一句**（`--only NN`），不要为一句词牺牲全片音色。

### 30. 参考音 ≤ 12 s 就以为安全 → 偶发"句首续写"没查出来
参考音 11.87 s（没超 12 s）时，`--retries 4` 的 15 句里仍有 1 句被续写了参考末句
（`I need a new way. Bananas are…`），把该句从 3.4 s 撑到 5.3 s。
`asr_check.py` 只查**漏词**，多出来的词它不报 —— 必须带词级时间戳查"多词"。
**修复**：判据 = `hyp` 出现目标台词之外的词（≥2 个）或**目标首词起点 > 0.25 s**；
定位目标首词起点、剪掉之前的内容（留 0.06 s 起音），原文件存 `.bak`。
详见 `references/tts-voice.md` §9.1。

### 31. 把 ASR 同音误判当缺陷 → 白重录一遍
whisper 对同音词常误判：整页主题词 `pear` 一律听成 `pier/pure/peers`，`golden` → `gold and`。
**修复**：`hyp` 与 `ref` 只有同音差异、**句子结构一致** → 音频大概率没问题，别重录；
但要区分真错（结构变了）：`A pear is a kind of…` 被连读成 `appear as a kind of…` 就得重录。

### 32. 中途重启/中断 → 配音从头重录
`synth_f5.py` 不做幂等，`run_stage.sh` 的"跳过已存在产物"**不含 TTS**；重跑会整页每句重录。
**修复**：每句 wav 是边合成边落盘的 → 用 `--only <缺的镜号>` 只补缺的句子（`tts-voice.md` §9.3）。
另：**辅助脚本别放 `/tmp`**，macOS 重启会清空，本轮批量因此丢过一次续跑脚本。

---

## 流程类

### 13. 别在剧本有矛盾时往下做
最贵的错误。矛盾在剧本阶段是"改一行字"，到视频阶段是"重生成 N 段 + 重合成"。

### 14. 别一次性生成整片
单次生成上限通常只有几秒（如 15s），必须按镜头生成再拼接。总时长靠**逐镜时长之和**凑，而不是靠模型一次出长片。

### 15. 用户确认点不要省
见 `references/checkpoints.md`。尤其是**角色**和**配音**——这两个是最贵的返工项。
---

## 分镜 / 识图阶段

### 22. 视觉模型返回空 content → 质检全部"未判定"
思考模型（Qwen3.5-397B）的思考链 token 也算进 `max_tokens`。prompt 里带上整段 `scene` 后，
思考常常吃掉全部上限，`content` 返回空串，JSON 解析全部失败（现象：报告里全是"模型未返回可解析的 JSON"）。
**修复**：请求体带 `chat_template_kwargs: {"enable_thinking": false}`（实测 1s 出结果、42 token）；
若网关不认这个参数仍返回空，退回开思考 + `max_tokens: 4096`。`qa_storyboard.py` 内置这两档回退。

### 23. 景别词埋在长句里 → 特写镜被画成全身中景
实测 163 镜里 16 镜不合格，绝大多数是 `EXTREME MACRO CLOSE-UP / Close-up / Macro` 被无视，
模型照常给一张全身中景（page008 shot05 要喙部微距，出的是整只鸵鸟站姿）。
生图模型对 prompt **前部**的指令更敏感，埋在中间的长句里等于没写。
**修复**：`gen_storyboard.py` 的 `build_prompt()` 从 `scene` 抽出景别词与朝向，提到最前面：
`FRAMING — follow exactly: EXTREME MACRO CLOSE-UP.` + `SCREEN DIRECTION — the character faces the LEFT…`；
命中 `MACRO / EXTREME CLOSE-UP / Legs only / no head / fills the frame` 时再补一句
"只有这个部位在画面内，身体其余部分必须在画外"。
配套要求：**写 `scene` 时必须带景别词与 `FACING LEFT/RIGHT`**，抽不到就白搭。

### 24. 复核页用 `../pageNNN/...` 引图 → 图片全裂
静态服务只暴露所给目录，上级目录的图加载不到，页面打开一片空白。
**修复**：`make_review.py` 把图片全部拷成**同级 .jpg**（顺带缩图省流量），页面只用同目录文件名。

### 43. `guard:false` 的生命周期阶段镜与 qa 口径打架
`qa_storyboard.py` 对 `guard:false` 一律要求"画面里 0 只角色"（`judge()`：`count not in (0, None)` 即硬失败）。
可生命周期的幼虫镜（卵 → 毛虫 → 蛹）画面上**确实有一条毛虫**，于是整批被判"空镜里出现了 1 只角色"
（page032 S04–S10、page034 S05–S10 共 13 镜）。

**两条出路**：① 记账接受（`qa_storyboard.py --accept shot05,…`）—— 画面本身是对的；
② 想让体检真的绿，就把唯一性护栏**写进 `scene` 自己带**（`guard:false` 时脚本不注入任何护栏）：
`EXACTLY ONE creature in the entire frame: a single tiny cartoon monarch caterpillar. No bird, no chick, no duck, no butterfly, no second creature, no human anywhere in the image.`

**教训**：动手前先判"这一镜到底应不应该出现角色"，再决定 `guard` 与 qa 口径，别等体检出来才发现口径打架。

## 分机执行 / 产物同步

### 25. `git add` 传了 `:(exclude)` pathspec → 一个文件都不暂存，还不报错
想用 `git add -f -- <目录> ':(exclude)<目录>/_prev'` 排除备份目录，结果**暂存区是空的、退出码 0**，
随后 `git diff --cached --quiet` 判定"无变更"直接跳过提交，产物根本没进库（本机 git 2.54 实测：
连 `:(exclude)zzz` 这种匹配不到任何东西的排除项都会让整个 add 变成空操作）。
**修复**：不用 pathspec 排除，改用 `find` 把目录展开成具体文件列表再 `git add -f -- <文件...>`；
排除规则（`_prev/`、`.DS_Store`、`__pycache__`、`*.pyc`）写在 `sync_artifacts.sh` 的 `expand_paths()` 里。
**教训**：批量提交脚本必须打印"实际暂存了几个文件"，光看退出码会把"什么都没提交"当成成功。

### 26. bash 里 `$VAR` 紧挨中文 → `unbound variable`
`echo "…（$TTSPY）"` 在 macOS 自带 bash 3.2 上会把全角括号的字节并进变量名，报 `TTSPY）：unbound variable`；
Ubuntu 的 bash 5 未必复现，所以这类脚本在本机看着好好的、到服务器上表现不同。
**修复**：变量只要后面紧跟非 ASCII 字符，一律写成 `${VAR}`。全项目脚本已统一（含 `$1` 这类位置参数）。

### 27. 片段不齐就合成 → 出半截成片
G4 搬到服务器后，本机很可能只 pull 到一部分 `clips/`。此时 `build_video.py` 出来的成片会缺镜、
时长也不对，比没有成片更难发现。
**修复**：`run_stage.sh` 在 G5 之前把 `tmp/pageNNN/clips/shotNN.mp4` 数量与 `len(brief.shots)` 对齐，
不齐就跳过该页并提示先从共享盘取回，确实要强行合成才加 `--force-g5`。
同理 G4 之前查 `tmp/pageNNN/storyboard/shotNN.png` 数量，不齐直接报错。

## 排产 / 耗时评估

### 28. 凭印象估阶段耗时 → 排产、并行度、瓶颈判断全错
**现象**：把 G3 生图当成瓶颈（"20 张图要几十分钟"），于是给 G3 加并发、把 G2 当"抢算力"的对手，
排产围着错的瓶颈转。实测（1344×768 / `qwen-image-2.1` / 带 `ref.png`）：**串行 30.9 s/张，
并发 3 = 52.7 s 出 3 张（3.4 张/分）**，一页 20 镜的 G3 只要 **≈ 6 分钟**；而 G4 单段 2–10 分钟、
一页 15–70 分钟，**贵 5–15 倍**。

**修复**：
- 排产前读 `references/throughput.md`，或直接量一遍：`scripts/bench_gateway.py --ref <W>/character/ref.png`。
- `--jobs 3` 是甜点：实测并发 6 只多 19% 吞吐，单张延迟从 31 s 涨到 89 s（延迟变长 → 更容易撞超时重跑）。
- 别把 G2 当 G3 的算力对手：G2 只有 3 张（G3 的 1/7），且并发 3 实测无排队惩罚。
- **瓶颈是 G4（网关排队）与 G5 配音（本机 MPS 串行）**，不是 G3。想压工期是给 G4 找更多配额/分机，
  不是给 G3 加并发。
- 平均快 ≠ 不会卡：带 4 视图 turnaround 当参考图的请求出现过 >19 min 不返回，`timeout=1200` 的兜底要留。

### 44. 网关排队：轮询超时 ≠ 生成失败
实测提交一张 1:1 standard 图后**排队 20 分钟**触发客户端超时（`generate_image` 的 `timeout=1200`），
但事后查任务状态是 `succeeded`、`elapsed=8.8s` —— **算力只花了 8.8 秒，其余全在队列里**；
新任务提交时响应里的 `queue_position` 会告诉你前面排了几个。

**做法**：① 超时后**先查任务状态再决定要不要重提交**（重提交只是再排一次队）；
② 查任务要带 `?upstream=imagery`，否则报"缺少 upstream 参数"；③ 批量并发仍然只开 2–3 路；
④ 排队长短波动很大（同一晚从 `queue_position=8` 到 2 都见过），把"排队时间"和"生成时间"分开记账。

## 目录 / 路径

### 34. 把产物写进 `work/`，或让脚本猜产物在哪 → 要么被 gitignore 静默吞掉，要么取不到 `ref.png`
**现象**（2026-10-19 起一页分两个根，见 `kid-english/README.md` §5）：
入库件在 `<分类>/work/pageNNN/`，产物在 `<分类>/tmp/pageNNN/`。

- 产物写回 `work/`：`.gitignore` 的兜底规则（`work/page*/clips/` 等）会**静默**忽略它 ——
  看 `git status` 一切正常，文件其实永远进不了库；更糟的是下次有人以为"产物在库里"。
- 依赖脚本的缺省推断：`gen_storyboard.py` 的 `--ref` 缺省是 `<out>/../character/ref.png`、
  `qa_storyboard.py` 的 `--storyboard` 缺省是 `<out>/..`。产物根在 `tmp/` 时这两个缺省都指到
  `tmp/.../character/ref.png`（不存在）→ 报"找不到参考图"或按错目录体检。

**修复**：
- 所有"页"的路径都从两个根拼：`--root <分类>/work`（入库件）+ `--tmp`（产物，缺省 `<root>/../tmp`）。
  唯一权威定义在 `scripts/_paths.py`，**别在脚本里再写一套推断**。
- 生成类脚本收显式 `--out`：产物一律 `<tmp>/pageNNN/<stage>`；`character/ref.png` 用 `--ref-out` 直接写回
  `<work>/pageNNN/character/ref.png`；分镜相关的 `--ref` / `--storyboard` 显式传（完整命令表见 SKILL.md §0.1）。
- 自查：`status.py --root <分类>/work`（两个根都看）与 `git status --ignored` 一起看，
  确认"该入库的在库、产物在被忽略的 tmp/ 下"。
### 35. 软链锚点（共用角色）：悬空 / 被展开成文本 / 被 `tar` 拷成多份

**背景**（2026-10-19 定）：多页共用同一角色的锚点，实体在 `work/characters/<id>.png`，页内
`work/pageNNN/character/ref.png` 是指向它的**相对软链** `../../characters/<id>.png`（见 `kid-english/README.md` §5.1）。
`ref.png` 是 G4 在服务器上的输入 —— 软链出问题，表现就是"G4 找不到参考图"或"角色换了"。

- **悬空**：`characters/<id>.png` 被改名/删除，或页目录被 `mv` 到别处 → 链接指不到东西。
  `status.py` 会把 G2 显示成缺角色，`anchor.py check` 直接报"软链悬空"。
- **被展开成文本**：在 `core.symlinks=false` 的机器上 checkout，软链会变成内容为
  `../../characters/child-vehicle.png` 的几十字节文本文件 —— 看着"文件在"，实际不是图。
  `anchor.py check` 会报出来。
- **被拷成多份**：`tar`、Finder 复制、网盘同步会把软链展开成实体副本（`git clone`、`cp -a` 不会）。
  所以跨机搬 `work/` 一律走 git，别用 tar/网盘。
- **改锚点要改对地方**：改共用锚点就改 `characters/<id>.png`（全组生效）；别去改页内那份 ——
  它是软链，`>` 重定向或编辑器"另存"可能把链接替换成实体文件，那一页就脱组了。
- 自查：`anchor.py check --root <分类>/work`（悬空/展开/孤儿/不一致）+
  `anchor_audit.py --root <分类>/work`（谁和谁共用一张，动之前先看影响面）。
### 45. 车辆页的车没有定妆图 → 同一页里"车在每镜各长一副样子"

**现象**（2026-10-23 实测 page094 扫地车）：G3 只挂小男孩定妆图，车完全靠 `scene` 文字描述、
18 镜各自生成 → 同一页里出现好几种扫地车（驾驶室造型、黄色条纹、刷子颜色都不同），
视觉模型判"是不是同一辆车"只给 **2/10**；用户看到的就是"车一动，车表面就变"。

- 只给 G4 的 motion 加车的文字描述**没用**（A/B 实测 2 分，与不加一样）。
- G4 把车定妆图当 `refs` 传进去，车体确实锁死（10/10）、车身也不再乱冒生成文字，
  但**构图被带偏**：车明显变大、机位变低，与分镜首帧像素差 61–68（不挂 ref 是 25–29）；
  紧裁切图 / 同片实景帧 / 白底定妆图三种 ref 都偏。挂"本镜首帧"当 ref 则构图保住、车体照漂（2 分）。
- 车身上的小 logo 文字（旧分镜 OCR 出 `UFAN` / `SHERPI CR840`）同属"画面里不许有文字"，挂无文字定妆图后消失。

**修复**：车的定妆图挂到 **G3 分镜阶段，每镜都挂**（`brief.json` 的 `refs`，见 `staged-generation.md` G3）：

1. 每页一张 `work/pageNNN/vehicle/ref.png`：单张 3/4、**带街景底**、无文字，生成时用本页分镜裁切图当参考
   （同片同款）。白底定妆图当分镜 ref 会把分镜背景带成灰底。四视图放 `tmp/pageNNN/vehicle/turnaround.png` 给人看设计。
2. `brief.json`：`"character_refs": ["character/ref.png"]`（只在 `guard=true` 的镜挂）+
   `"refs": ["vehicle/ref.png"]`（**每镜都挂** —— 空镜里出现的往往正是车）。
3. 复验三件套：跨镜一致性判分、`qa_storyboard.py`、OCR 扫文字。

实测：page094 跨镜一致性 **2/10 → 10/10**，与定妆图 10/9/10，逐镜 QA 18/18，18 张 OCR 全无文字。

### 46. 只改了画面却整段跑 G5 → 配音换 take，成片时长被顶到上限

**现象**（2026-10-23，page094 车辆试点）：G3/G4 重出画面后重合成，图省事直接
`run_stage.sh --stage g5`。G5 里**配音是每次必跑**的（`synth_f5.py --fit --retries`），
其中 2 句缓存未命中、换了 take → 镜长变长 → 成片 **58.28s → 59.81s**（page094 上限 60s），
卡在 59.5s 时长护栏上；字幕顺延/变速统计也从"变速 1 句"变成"0 句"。
旧的 `voice/*.wav` 在 G5 里被 `find … -delete` 删掉再重拷，**旧 take 不可恢复**（除非重掷）。

**只改画面 / 时长的正确路径**（配音、配乐、字幕时间轴全部沿用）：

```bash
python3 scripts/make_subs.py --brief <W>/brief.json --out <T>/subs
python3 scripts/build_video.py --brief <W>/brief.json --project <T>
```

`build_video.py` 每次都会用 `clips/` 里的新片段重切 `parts/`（不跳过已存在文件），
所以换画面不必删 `parts/`。

- 什么时候才该整段跑 G5：改了台词 / 语速 / 镜头时长、或 `voice/`、`music/` 本来就不齐。
- 护栏：G5 结束后成片 > 59.5s 会打印"停下来问用户，不要自行压缩" —— 照做，别自己砍句子。
### 47. G3 不显式给角色参考图 → 缺省解析到 tmp 里，角色参考图挂不上

**现象**（2026-10-23，083–102 车辆页）：`gen_storyboard.py` 的缺省角色参考图是
`<out>/../character/ref.png`，而 `--out` 通常给 `<T>/storyboard` → 解析成
`<T>/character/ref.png`（tmp 里只有 `expressions.png` / `turnaround.png`，**没有 `ref.png`**），
于是打印"警告：未找到参考图"，`guard=true` 的镜**只靠 brief 里的文字描述画主角**。
不报错、不中止，很容易一路跑完才发现主角长得和别的页不一样。

**正确做法**（两处都做，任一处生效即可）：

- 车辆/道具页的 brief 顶层显式写 `character_refs: ["character/ref.png"]`（相对 brief 目录解析）——
  与 `refs` 并列，page094 起就是这么写的；
- 命令行也带上：`--ref <W>/character/ref.png`（`--ref` 优先级最高，逗号分隔可多张）。

**顺带一条**：车定妆图本身**不能带角色/人物**。v1 的裁切没排除画面右侧的小男孩，
结果定妆图里带上了他；这份定妆图每镜都挂（含空镜），会把主角"吸"回空镜画面。
挑参考镜时优先用 `guard=false` 的空镜里"整车完整可见 + 画面里没有人（含驾驶室里的驾驶员）"
的那一镜；宽/中景优先。用视觉模型批量筛比人眼翻 18 张快：

```bash
# 每页对 shot02..15 问一遍"有人吗/整车可见吗"，挑第一个干净的当 ref
python3 <辅助脚本> page083 page085 ...      # 见 ~/.macey-tmp/screen_pick.py 的写法
```

实测：083（消防车旁站着消防员+大火）、089（车太远）、102（有人吊在直升机下）
三页的 v1 定妆图不合格，换镜重出后 20 张全部"单车、无人、OCR 无文字"。