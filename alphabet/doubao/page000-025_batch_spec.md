# 字母系列 Alphabet page000–page025 批量生成规范

> 用途：26 个字母各一集（page000=A … page025=Z）的**唯一生成口径**。
> 权威依据：`kid-english/README.md` §2.3 单页契约；参考格式：`kid-english/batch1-mixed/work/page001/`（brief.json / script.md / README.md）。
> **种子页即最高优先级样例**：`alphabet/work/page000/`（A）、`page001/`（B）、`page002/`（C）三页是已冻结模式的完整示范，任何与本规范的冲突以种子页为准。
> 更新：2026-10-19

---

## 1. 输出位置与文件

- 每页三份入库件，写入 `alphabet/work/pageNNN/`：
  - `brief.json`（合法 JSON，G2–G5 参数源）
  - `script.md`（完整剧本：故事线 / 分镜脚本 / 连贯性检测 / AI 生成提示词 / 技术参数）
  - `README.md`（页说明）
- **不生成任何图片**。海报 `pageNNN.png` 是源素材、由负责人另行提供；`character/`、`tmp/` 不建。
- 每页全片只允许**一个角色**（该字母拟人），硬护栏。

## 2. 26 字母参数表（直接采用，禁止改动）

| page | 字母 | 音 | 代表词（按出场序） | 角色名 | 主色 | 口癖 |
|:--|:--|:--|:--|:--|:--|:--|
| page000 | A | /æ/ | Apple · Ant · Alligator | Annie | #FF5252 苹果红 | A-a-a-Apple! |
| page001 | B | /b/ | Ball · Banana · Bear | Benny | #2979FF 球蓝 | B-b-b-Ball! |
| page002 | C | /k/ | Cat · Car · Cookie | Cody | #FF9800 橙 | C-c-c-Cookie! |
| page003 | D | /d/ | Dog · Duck · Door | Danny | #FFD600 鸭黄 | D-d-d-Door! |
| page004 | E | /e/ | Egg · Elephant · Elf | Eddie | #43A047 蛋绿 | E-e-e-Egg! |
| page005 | F | /f/ | Fish · Fox · Flower | Fifi | #FF4081 鱼粉 | F-f-f-Flower! |
| page006 | G | /g/ | Goat · Grapes · Gorilla | Gabby | #9C27B0 葡萄紫 | G-g-g-Grapes! |
| page007 | H | /h/ | Hat · Horse · Hen | Harry | #00ACC1 马青 | H-h-h-Hat! |
| page008 | I | /ɪ/ | Ink · Igloo · Insect | Iggy | #3F51B5 墨靛 | I-i-i-Ink! |
| page009 | J | /dʒ/ | Juice · Jam · Jelly | Joey | #D81B60 果酱红 | J-j-j-Jelly! |
| page010 | K | /k/ | Kite · Kangaroo · Key | Katie | #FFC107 风筝金 | K-k-k-Kite! |
| page011 | L | /l/ | Lion · Leaf · Lamp | Lily | #8BC34A 叶绿 | L-l-l-Lamp! |
| page012 | M | /m/ | Monkey · Moon · Milk | Milo | #5C6BC0 月蓝 | M-m-m-Milk! |
| page013 | N | /n/ | Nest · Nose · Nut | Nora | #8D6E63 果仁棕 | N-n-n-Nest! |
| page014 | O | /ɒ/ | Octopus · Orange · Owl | Ollie | #FF7043 章鱼橙 | O-o-o-Orange! |
| page015 | P | /p/ | Pig · Penguin · Pizza | Pip | #F06292 猪粉 | P-p-p-Pizza! |
| page016 | Q | /kw/ | Queen · Quilt · Quarter | Quinn | #00BFA5 王后薄荷 | Q-q-q-Queen! |
| page017 | R | /r/ | Rabbit · Robot · Rainbow | Ruby | #FF6F00 彩虹橙 | R-r-r-Rainbow! |
| page018 | S | /s/ | Sun · Snake · Star | Sam | #FDD835 太阳金 | S-s-s-Star! |
| page019 | T | /t/ | Tiger · Train · Turtle | Tilly | #D32F2F 虎红 | T-t-t-Turtle! |
| page020 | U | /ʌ/ | Umbrella · Uncle · Up | Uppy | #7E57C2 伞紫 | U-u-u-Up! |
| page021 | V | /v/ | Van · Volcano · Vase | Vivi | #FF5722 火山橙 | V-v-v-Van! |
| page022 | W | /w/ | Whale · Window · Watermelon | Winnie | #03A9F4 鲸蓝 | W-w-w-Watermelon! |
| page023 | X | /ks/ | Box · Fox · Xylophone | Xylo | #607D8B 木琴灰蓝 | X-x-x-Xylophone! |
| page024 | Y | /j/ | Yarn · Yak · Yo-yo | Yoyo | #FFEB3B 毛线黄 | Y-y-y-Yo-yo! |
| page025 | Z | /z/ | Zebra · Zoo · Zip | Ziggy | #6A1B9A 斑马紫 | Z-z-z-Zip! |

主题词（英文标题用，锁定）：A Apple Orchard · B Bouncy Ball Party · C Cool Car Ride · D Happy Duck Pond · E Egg-cellent Garden · F Fishy Flower Field · G Grape Mountain · H Hat & Horse Fun · I Ice-cool Igloo · J Jam & Jelly Party · K Kite in the Sky · L Leafy Lamp Room · M Moon & Milk Night · N Nosey Nest · O Orange Octopus Bay · P Penguin Pizza Picnic · Q Queen Quilt Castle · R Rainbow Robot Ride · S Sunny Star Garden · T Tiger Train Ride · U Umbrella Upside World · V Volcano Vase Garden · W Whale Watermelon Lake · X Xylophone Box Band · Y Yak & Yarn Room · Z Zebra Zoo Zip。

**拼读细节约束**：
- 每个词出场时字幕用「{字母} is for {Word}」句式（如 "A is for Apple"），代表词首音必须与该字母音一致（X 页按表内词处理：Box/Fox 的 /ks/ 收尾音、Xylophone 为传统例外，不在片中解释）。
- 口号统一：「See it, Say it, Sound it out!」中文「看一看，说一说，拼出来！」——26 页完全一致。

## 3. 六拍结构与 12 镜骨架（每页固定 12 镜，时长合计 49.0s）

| 拍 | 镜 | 时长 | 景别/运镜（label 模式） | 字幕模板（en / cn） | 动作要点 |
|:--|:--|:--|:--|:--|:--|
| ① 开场钩子 | S1 | 3.8 | 角色登场 · 中景，平视，轻微推近 | Hi! I'm letter {X}! I'm {Name}! / 嗨！我是字母 {X}！我叫 {Name}！ | 角色从画面中央蹦跳登场，挥手，灿烂笑容（亮相固定动作） |
| ① 开场钩子 | S2 | 3.8 | 喊字母音 · 中景，正面，缓推 | {X} says /{sound}/! /{sound}/! / 字母 {X} 发 /{sound}/ 的音！/{sound}/！ | 角色凑近镜头，嘴张大成字母音口型，两粒小音效星光弹出 |
| ② 音素强化 | S3 | 4.2 | 口型特写 · 极近特写，慢速 | Watch my mouth! /{sound}/ — / 看我的嘴巴！/{sound}/—— | 极近特写嘴巴，夸张慢速张开做字母音口型，下巴下落、停顿 |
| ② 音素强化 | S4 | 4.2 | 音素重复 · 中近景，弹跳 | /{sound}/ /{sound}/ /{sound}/! {口癖}! / /{sound}/ /{sound}/ /{sound}/！{口癖}！ | 边跳边重复字母音三次（一蹦一音），落地咯咯笑（口癖出场固定位） |
| ③ 代表词1 | S5 | 3.8 | 词1 · 中景，角色指向左 | {Letter} is for {Word1}! / {Letter} 是 {Word1}（{Word1中文}）！ | 词1道具在左侧弹出（带星光）；角色转头向左、开心指认 |
| ③ 代表词2 | S6 | 3.8 | 词2 · 中景，角色指向右 | {Letter} is for {Word2}! / {Letter} 是 {Word2}（{Word2中文}）！ | 词2道具在右侧弹出；角色转头向右指认 |
| ③ 代表词3 | S7 | 3.8 | 词3 · 中景，角色指向前 | {Letter} is for {Word3}! / {Letter} 是 {Word3}（{Word3中文}）！ | 词3道具在中央前侧弹出；角色跳前一步指认 |
| ④ 押韵 chant | S8 | 4.2 | chant 词1 · 中景，角色与词1并排 | {Word1}! /{sound}/ /{sound}/ {Word1}! / {Word1}！/{sound}/ /{sound}/ {Word1}！ | 角色面向词1打节拍小舞步，chant 节奏 |
| ④ 押韵 chant | S9 | 4.4 | chant 三词 · 全景，三道具一字排开 | {Letter} is for {Word1}! {Letter} is for {Word2}! {Letter} is for {Word3}! /{sound}/ /{sound}/ /{sound}/! / {Letter} 是 {Word1}！{Letter} 是 {Word2}！{Letter} 是 {Word3}！/{sound}/ /{sound}/ /{sound}/！ | 角色沿左→中→右逐个指认三道具，结尾连跳三下 |
| ⑤ 拼读预演 | S10 | 4.4 | 首音拼读 · 中近景，角色指词1 | {Letter} says /{sound}/, and {Word1} starts with /{sound}/! / {Letter} 发 /{sound}/ 的音，{Word1} 以 /{sound}/ 开头！ | 先指自己嘴巴、再指词1，把字母音与词首音连接起来 |
| ⑤ 拼读预演 | S11 | 4.2 | 跟读预演 · 中景，对镜头 | Now you! /{sound}/ ... /{sound}/ ... {Word1}! Yay! / 轮到你了！/{sound}/ …… /{sound}/ …… {Word1}！耶！ | 对镜头做出邀请手势，口型两次 /sound/ 再带出词1，最后拍手 |
| ⑥ 结尾口号 | S12 | 4.4 | 结尾口号 · 全景，角色居中，彩带烟花 | See it, Say it, Sound it out! Bye-bye! / 看一看，说一说，拼出来！拜拜！ | 角色欢快起跳，四周爆彩带与星光，挥手告别（收尾固定动作） |

时长锁定：S1 3.8 / S2 3.8 / S3 4.2 / S4 4.2 / S5 3.8 / S6 3.8 / S7 3.8 / S8 4.2 / S9 4.4 / S10 4.4 / S11 4.2 / S12 4.4 = **49.0s**（40–60s 内）。

## 4. 角色、世界观与场景写作规则（冻结）

### 4.1 角色定妆（character 字段口径）
句式照 page002：`{Name}, a personified uppercase letter {X}: a chubby rounded capital letter {X} in {主色名} ({主色hex}), two big round sparkling dark eyes with large white highlights, rosy pink cheeks, a small cheerful smiling mouth, two stubby little arms with round mitten hands, two short stubby legs with round feet, a tiny tail nub. Bouncy, friendly, always cheerful. No accessories, no clothes.`（可微调形容词但必须保留：字母本体拟人、大眼高光、圆手圆脚、无配饰。）

### 4.2 统一世界观（每镜 scene 复用的「梦幻字母舞台」）
`A dreamy letter world: one soft rounded pastel ground curve, a few fluffy white clouds, gentle floating sparkles, everything softly tinted in the letter's main color palette ({主色名} tones), warm cheerful soft light, clean simple background, cinematic 16:9.` 每镜 scene = 世界描述 + 本镜道具/角色元素 + 构图定位（照种子页写法，角色居中偏右、道具左/右/前侧弹出）。

### 4.3 道具不拟人（guard 硬护栏）
代表词以**普通道具/静物/自然动物**形式出现：无卡通表情、无拟人动作、不表演、不互动；全片唯一会说话、有表情、会动的角色是字母 {X} 本人。动物的词（ant/cat/bear/alligator/fox/gorilla/elephant/horse/hen/insect/kangaroo/lion/monkey/owl/pig/penguin/rabbit/snake/tiger/turtle/whale/yak/zebra/fox…）一律画成安静的自然形态，无表情化处理。

**特殊词呈现规则**（固定）：
- 人物类词：Queen（Q）→ 金色皇冠+紫色披风静物道具；Uncle（U）→ 男士礼帽静物道具；Elf（E）→ 尖顶绿色精灵帽静物道具。一律不出现人形与人脸。
- 天体类词：Sun（S）→ 无面孔的圆形太阳道具；Moon（M）→ 无面孔的月牙道具。不得给道具画笑脸。
- 方位类词：Up（U）→ 向上的发光箭头道具。
- X 页（page023）：S10 字幕「X says /ks/, and Box ends with /ks/!」、S11「Now you! /ks/ ... /ks/ ... Box! Yay!」（/ks/ 按收尾音处理，Xylophone 为传统例外，不在片中解释）；词1 Box（左）→ 词2 Fox（右，自然动物）→ 词3 Xylophone（前，木琴道具）。

### 4.4 双语字幕
每镜必须有 sub_en（英文在上）+ sub_cn（中文在下），按 §3 模板；中文译文用括号附注代表词中文义（如「A 是 Apple（苹果）！」）；音标一律小写斜杠写法如 /æ/。

### 4.5 screen_direction 写法
按种子页句式：固定左右锚点（词1 左 / 词2 右 / 词3 中央前 / 角色居中偏右面向镜头）、转向用转头交代不超过 90°、S9 唯一横移段（左→中→右）、结尾回中央。

## 5. brief.json 字段口径

顶层字段（照 page001/002，路径改为新布局）：`title`（"字母{X}的{主题中文} / {Name}'s {English theme}"）、`page`、`source_poster`（"work/page{NNN}/page{NNN}.png"）、`script`（"work/page{NNN}/script.md"）、`target_duration`（49.0）、`max_duration`（60.0）、`screen_direction`、`style`、`character`、`shots`[12 镜：id/duration/label/sub_en/sub_cn/scene/motion]、`_note`（"G1 简报：字母系列 6 拍结构，page000=A…page025=Z，统一开场/结尾口号 'See it, Say it, Sound it out!'"）。

`style` 冻结为：`Stylised 2.5D cartoon animation frame. Character designed like 2D anime: clean uniform outlines, exaggerated cute chibi proportions, big expressive eyes - rendered with 3D lighting and materials: glossy specular highlights, soft 3D shadows, high saturation, bright punchy colours. Looks like 2D anime but lit like 3D. Family-friendly children's animation, cinematic 16:9 frame, no text, no subtitles, no watermark. Dreamy pastel letter world tinted in {主色名}, soft rounded stage, fluffy white clouds, gentle sparkles, warm cheerful lighting.`（颜色段随字母变）

## 6. script.md 章节口径（照 page001/002 的骨架，内容为字母版）

头部：`# 🎬 Page {NNN} - 字母 {X}（{letter name}）英语启蒙视频剧本` + 引用块（方法论/风格 2D 拟人卡通动画（Stylised 2.5D）/ 总时长：约49秒（60秒内）/ 分镜数：12个镜头 / 比例：16:9）。

六部分：
1. `## 📖 故事线（节拍拆解）`：核心叙事（一句话，字母角色 X 在梦幻字母舞台认识 3 个代表词并学会字母音）+ 节拍列表 6 条（拍名、秒段、内容、情绪）+ 情绪曲线（如 兴奋→认真→惊喜→欢乐→得意→元气）。
2. `## 🎬 分镜脚本（含衔接检测）`：S01–S12 各块，字段：主体 / 动作（起始-中间-结束，结束状态为下镜铺垫）/ 场景 / 光影 / 运镜 / 衔接（上镜结束=本镜开始）/ 字幕（英文在上、中文在下两行）。每镜的 scene/motion 与 brief.json 对应但用中文叙述。
3. `## ✅ 连贯性检测报告`：动作衔接检测表（S01→S02 … S11→S12，上镜结束状态 vs 本镜起始状态 全 ✅）+ 视觉流检测（视线/空间/运动方向/情绪连续，逐条 ✅）+ 四要素检测（主体全程唯一字母角色 ✅、动作起始-中间-结束 ✅、景别变化 ✅、衔接动势连续 ✅）。
4. `## ✅ AI视频生成提示词`：一个完整英文 prompt 代码块，含：主角定妆、统一世界观、开场、镜头切换逐镜动作+字幕、chant、拼读、结尾口号、场景/光影/运镜、底部双语字幕（英文在上白色粗体带黑描边、中文在下）、风格、质量；末尾加一行护栏：`Only one character (the letter {X}) in the entire frame. Word props appear as simple non-personified objects. No other characters, no humans.`
5. `## 📋 技术参数`：总时长约49秒 / 分镜数12个 / 模型 seedance_2.5 / 比例 16:9 横版 / 风格 2D 拟人卡通（Stylised 2.5D）/ 情绪曲线。

## 7. README.md 模板（页说明风格，照 page001 的信息密度，内容为字母版）

```
# page{NNN} · 字母 {X}（/{sound}/）

> 字母系列第 {N} 集。系列契约见 `kid-english/README.md` §2.3 与 `alphabet/doubao/page000-025_batch_spec.md`。

## 本页信息

| 项 | 值 |
|:--|:--|
| 字母 / 字母音 | {X} / /{sound}/（区分 letter name 与 letter sound，本集以字母音为主角） |
| 代表词 | {Word1} · {Word2} · {Word3} |
| 角色 | {Name}（拟人字母 {X}，主色 {主色名} #{hex}，口癖「{口癖}」） |
| 时长 / 分镜 | 约 49 秒 / 12 镜 |
| 主题 | {主题} |

## 六拍结构
（6 行表：拍 / 秒段 / 内容）

## 文件与流程说明
- `brief.json`：G1 简报，G2–G5 参数源；`script.md`：剧本；`page{NNN}.png`：海报源素材（负责人另行提供，未随本页生成）。
- 后续 G2 定妆 / G3 分镜 / G4 片段 / G5 成片走 `skills/kids-english-video` 标准流程，产物落 `alphabet/tmp/page{NNN}/`。

## 备注
- 统一开场「Hi! I'm letter {X}!」、统一结尾「See it, Say it, Sound it out! Bye-bye!」为系列记忆点。
- guard：全片仅 {Name} 一个角色，代表词为不拟人道具。
```

## 8. 交付与自检清单（每页必过）

- [ ] `alphabet/work/page{NNN}/` 下三份文件齐全；brief.json 用 `python3 -m json.tool` 校验为合法 JSON。
- [ ] brief.json 含 style / character / 12 个 shots，每镜有 id/duration/label/sub_en/sub_cn/scene/motion；时长合计 49.0s（40–60 内）。
- [ ] script.md 含分镜脚本 / 连贯性检测 / AI 生成提示词 / 技术参数四部分；字幕与 brief.json 一致。
- [ ] 全片仅字母 {X} 一个角色；代表词首音与字母音一致（X 页按 §2 处理）；六拍齐全；口号与开场统一。
- [ ] 产物副本落入本 agent 的 `artifacts/` 并回报绝对路径；文件过 verifier-hub 校验。
