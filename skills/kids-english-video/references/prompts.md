# Prompt 模板

## 1. 风格块（全片统一，逐字复用）

**C · 2D+3D 混合（推荐默认）**
```
Stylised 2.5D cartoon animation. Character designed like 2D anime: clean uniform outlines,
exaggerated cute chibi proportions, big expressive eyes - rendered with 3D lighting and materials:
glossy specular highlights, soft 3D shadows, high saturation, bright punchy colours.
Looks like 2D anime but lit like 3D. Family-friendly children's animation, cinematic 16:9 frame,
no text, no subtitles, no watermark.
```

其他档位（供用户选择时对比）：
- **A 2D 动画**：`Flat 2D hand-drawn anime style, clean line art, cel shading, soft watercolour backgrounds, Ghibli-inspired warmth, no 3D rendering.`
- **B 3D 皮克斯**：`3D animated feature film look, Pixar-style, soft plush fur, subsurface scattering, shallow depth of field, high-key lighting.`

**光影块**（按场景替换）
```
Warm golden afternoon sunlight, soft volumetric sunbeams, gentle rim light on the fur.
```

**场景块**（必须写死屏幕方向）
```
室内：Cosy living room: round woven basket bed, wooden cat tree, ceramic food bowl, warm wooden
floorboards. A tall French window with an OPENED sash and drifting sheer white curtain is on the
LEFT side of the frame; the room interior is on the RIGHT side.
花园：Sunny garden: bright green grass, tiny wildflowers, a low stone wall far in the distance on
the LEFT, a big leafy tree on the LEFT. The house facade with the open window and the wooden door
is on the RIGHT side of the frame.
```

**唯一性护栏**（防止模型复制出多只角色）
```
EXACTLY ONE kitten in the entire frame. No second cat, no other animals, no humans.
```

---

## 2. 角色块（逐字复用，保证一致性）

```
Momo, a 4-month-old silver tabby kitten: round face, huge round emerald-green eyes with big white
highlights, small pink nose, pink inner ears, long upright white whiskers, soft silver-grey fur with
darker grey tabby stripes, white chest, four white paws like socks, long tail with a pale tip.
No collar, no accessories.
```

---

## 3. 三视图 prompt

```
{STYLE} {CHARACTER}
PROFESSIONAL CHARACTER TURNAROUND SHEET. Show the SAME character in four full-body views standing
side by side, all at exactly the same scale on one horizontal line, all facing the same way in a
neutral standing pose: (1) front view, (2) three-quarter view, (3) side profile view, (4) back view.
Clean character-model-sheet layout, thin light guide line under the feet, no perspective distortion.
Cinematic 16:9 frame, no text, no labels, no watermark.
```

## 4. 表情图 prompt

```
{STYLE} {CHARACTER}
PROFESSIONAL EXPRESSION SHEET. A clean 3x3 grid of nine head-and-shoulders busts of the SAME
character, identical scale and identical lighting in every cell, only the facial expression changes.
The nine expressions, left to right, top to bottom:
(1) happy and smiling with narrowed content eyes; (2) curious with wide-open sparkling eyes and head
tilted; (3) surprised with pupils tiny and mouth open in a small O; (4) focused and about to pounce,
pupils dilated, ears forward; (5) sad and disappointed, ears drooping, eyes looking down;
(6) excited and joyful, mouth open in a happy grin; (7) sleepy with half-closed heavy eyelids and a
small yawn; (8) proud and smug with chin up; (9) alert and startled, ears fully upright, eyes wide.
Cinematic 16:9 frame, no text, no labels, no watermark.
```

## 5. 单角色参考图 prompt（生成后用作出分镜的参考图）

```
{STYLE} {CHARACTER} CHARACTER REFERENCE PORTRAIT. EXACTLY ONE character, full body, standing in a
neutral pose, facing the camera three-quarter front. Plain flat light-grey studio background, soft
even lighting, full body in frame, no text, no watermark.
```

---

## 5.1 固定物件定妆图 prompt（车辆 / 道具，见 `vehicle-pages.md`）

**和角色锚点的差别：要带街景底，不要平背景。** 平背景当分镜 ref 会把分镜背景带成灰底。
生成时用**本页分镜里裁出来的车身图**当 `refs`（同片同款），落盘 `<W>/pageNNN/vehicle/ref.png`。

```
{STYLE} VEHICLE REFERENCE PORTRAIT. EXACTLY ONE <车名>, the whole vehicle in frame,
three-quarter front view, parked on a quiet city street, simple clean background, soft even
lighting, no text, no labels, no watermark. The <车名>: <配色一句话（车头/车身/涂装条纹/轮胎/部件）>。
```

- 写**正面描述**，别写否定句（"no big truck" 之类会召唤出对应主体，见 `pitfalls.md`）。
- 车身**部件按实际列全**（前刷、后箱、车顶灯、后视镜…）—— 漏掉的部件在分镜里就会各长一副样子。
- 四视图（给人看设计）另存 `<T>/pageNNN/vehicle/turnaround.png`，**不要**拿它当分镜 ref：会诱导出现多辆车。

---

## 6. 分镜首帧 prompt 结构

**顺序固定，缺一不可**：
`风格块 + 唯一性护栏 + 景别/朝向硬指令 + 角色块 + 场景块 + 光影块 + 画面描述`

例外：**空镜**（画面上不应出现角色的镜头，如"蛋出现裂缝"）在 brief 里写 `"guard": false`，
脚本会自动退化成 `风格块 + 景别硬指令 + 场景块`（护栏与角色块都去掉），见 `pitfalls.md` #21。

**景别/朝向硬指令由 `gen_storyboard.py` 自动从 `scene` 抽出并前置**（见 `pitfalls.md` #23）：

```
FRAMING — follow exactly: EXTREME MACRO CLOSE-UP. Only the named body part is inside the frame;
the rest of the character (head, eyes, body, wings, legs, tail) is OUT of frame and must not appear.
SCREEN DIRECTION — the character faces the LEFT side of the frame; head, beak/snout and body all
point that way.
```

因此**写 `scene` 必须满足**：
1. 句首（前 6 个词内）就出现景别词，用脚本认识的那一套写法：
   `EXTREME MACRO CLOSE-UP / MACRO / EXTREME CLOSE-UP / CLOSE-UP / CLOSE SHOT / MEDIUM CLOSE /
   MEDIUM SHOT / MEDIUM EYE-LEVEL SHOT / MEDIUM-WIDE / WIDE SHOT / WIDE LANDSCAPE SHOT /
   FULL-BODY SIDE VIEW / SIDE VIEW / SIDE SHOT / LOW-ANGLE SHOT / LOW-ANGLE MACRO / HIGH-ANGLE /
   OVERHEAD SHOT / ESTABLISHING SHOT / GROUND-LEVEL SHOT / WATER-LEVEL SHOT / UNDERWATER SHOT`。
   写 `Wide summer pond` 这类描述性用词抽不到景别，会被当成没有景别。
2. 有角色朝向的镜写死 `FACING LEFT`（或 `FACING RIGHT`、`TURNED TO THE LEFT`），
   全片默认朝左，反向镜单独标注。
3. 只拍局部的镜（喙/脚/腿/尾巴）要写清"别的部位出画"，否则模型会补一张全身：
   `... only the beak is in frame, no eyes, no head, no body.`

画面描述必须是**一帧静态画面**，写法：
```
Momo {姿态/动作瞬间}, {表情}, {与道具/环境的关系}. {景别}, {机位}, {构图说明}.
```

反例（写成了运动过程）：
```
The kitten walks to the window and then jumps up and looks outside.
```
正例（写成了一帧）：
```
Momo stands on the wooden window sill, four paws planted, long tail raised high and curved for
balance. Low-angle shot looking up, warm backlight and dust motes in the sunbeam behind it.
```

---

## 7. 视频片段运动 prompt 结构

`{风格块} Action: {起 → 中 → 止}`，只描述动作，不重复画面细节：

```
Action: The kitten springs forward to the left with front paws outstretched, misses the butterfly,
tumbles and rolls on the grass, then pushes itself up and shakes its head.
```

**注意**：
- 单镜不超过 2–3 个连续动作
- 用 `EXACTLY ONE ...` 护栏，模型很容易凭空多出一只
- 不要写"镜头切换"，模型做不了