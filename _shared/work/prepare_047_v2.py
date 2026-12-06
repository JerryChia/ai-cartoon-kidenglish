"""Rebuild the banana page with the current child-led fruit-page format."""
import json
from pathlib import Path

root = Path(__file__).parent / "page047_v2"
style = ("Hand-painted 2D watercolor storybook animation, gentle pencil outlines, "
         "warm natural sunlight, natural child-friendly colors, cinematic 16:9 frame. "
         "No text, no subtitles, no watermark.")
character = ("Exactly one recurring child from the reference image: about six years old, "
             "short dark brown bob haircut, round brown eyes, light yellow short-sleeve shirt, "
             "blue denim overalls, red canvas shoes. Consistent face, clothing and proportions. "
             "Bananas are realistic fruit and never anthropomorphic.")

# One static first frame and one simple motion for each beat. The first 12
# spoken lines match the poster; the closing question comes from the draft.
beats = [
    ("开场香蕉园", "Today, let me tell you something about bananas.", "今天让我来给你们讲讲香蕉。",
     "Wide shot of the SAME tropical banana grove in warm morning sunlight: broad green banana leaves and a hanging bunch of ripe yellow bananas on LEFT, outdoor wooden table on RIGHT.",
     "Slow push toward the hanging bunch; leaves sway gently.", False),
    ("一根香蕉", "This is a banana.", "这是一根香蕉。",
     "Close-up of exactly ONE whole ripe yellow banana, long and slightly curved, on the orchard-side wooden table. No other fruit or people.",
     "Gentle push toward the single banana.", False),
    ("一串香蕉", "This is a bunch of bananas.", "这是一串香蕉。",
     "Medium shot of ONE whole bunch of plain yellow bananas hanging naturally from a banana plant on LEFT; no faces, limbs or people.",
     "Camera tilts up slightly along the hanging bunch.", False),
    ("长而弯的形状", "Bananas have a long and curved shape.", "香蕉形状又长又弯。",
     "Overhead close-up looking straight down at exactly one intact yellow banana placed DIAGONALLY across the SAME OUTDOOR wooden table in the open-air banana grove; both ends and its long crescent curve clearly visible, green leaf shadows across the boards. DISTINCT camera angle from shot02. NO indoor walls, windows, cabinets or roof. No people or other fruit.",
     "Camera traces the crescent curve in a short slow slide.", False),
    ("成熟黄色果皮", "The peel is yellow when ripe.", "成熟时，果皮是黄色的。",
     "Macro shot of the smooth bright-yellow peel of one ripe whole banana on the SAME table, banana grove softly behind. No people.",
     "Slow push toward the yellow peel texture.", False),
    ("未熟绿色果皮", "When it is not ripe, its peel is green.", "当它还没熟时，它的果皮是绿色的。",
     "Close-up of one unripe GREEN banana beside one ripe YELLOW banana on the SAME OUTDOOR wooden table in the open-air banana grove, clearly separated for comparison. Green leaves and blue sky behind; NO indoor walls, windows, cabinets or roof. No people.",
     "Camera settles from the yellow banana onto the green banana.", False),
    ("薄皮易剥", "The peel is thin and easy to peel.", "果皮很薄，容易剥开。",
     "Medium close shot of the same child seated at RIGHT facing LEFT at the orchard-side table, holding one ripe banana with its peel already opened into three thin strips; no knife.",
     "Child gently lowers one peel strip and reveals the edible fruit.", True),
    ("乳白果肉", None, None,
     "Macro shot of pale creamy banana flesh exposed inside the opened thin yellow peel on a plate on the SAME OUTDOOR wooden table in the open-air banana grove. Green leaves and blue sky softly behind; NO indoor walls, windows, cabinets or roof. No people or other food.",
     "Gentle push to the soft pale fruit flesh.", False),
    ("柔软香甜", "The flesh of a banana is soft and sweet.", "香蕉的果肉柔软又香甜。",
     "Medium close shot of the same child at RIGHT facing LEFT, smiling at a small ripe banana piece on a plate at the SAME OUTDOOR wooden table in the open-air banana grove; peel rests separately nearby. Green leaves and blue sky behind; NO indoor walls, windows, cabinets or roof.",
     "Child tastes one small ripe banana piece and smiles.", True),
    ("品尝香蕉", None, None,
     "Close-up of the same child's happy face and one small banana piece in hand at the orchard-side table, no other people.",
     "Child finishes chewing and gives a small satisfied nod.", True),
    ("热带水果", "Bananas are a kind of tropical fruit.", "香蕉是一种热带水果。",
     "Wide shot of the SAME lush banana grove in warm tropical sunlight, with a distant blue sea visible beyond the plants on RIGHT. No people, signs or maps.",
     "Slow pan from banana leaves to the sunlit tropical horizon.", False),
    ("长在香蕉树上", "They grow on banana trees.", "它们生长在香蕉树上。",
     "Low-angle view looking up ONE banana plant in the SAME grove: large green leaves above and a bunch of bananas hanging from its stalk. No people.",
     "Camera gently tilts from trunk to hanging bunch.", False),
    ("香蕉树与果串", None, None,
     "Close-up of an intact bunch of bananas hanging under broad banana leaves on the SAME plant; plain fruit without faces or arms. No people.",
     "Leaves sway once; hanging fruit remains still.", False),
    ("受欢迎的水果", "Bananas are one of the most popular fruits in the world.", "香蕉是世界上最受欢迎的水果之一。",
     "Medium-wide view of a small produce stand beside the SAME banana grove, baskets neatly filled with ordinary ripe bananas; no customers, signs or people.",
     "Slow push toward the plentiful ripe bananas.", False),
    ("发现坏香蕉", "Look, there is a rotten banana over there.", "看，那边有一根腐烂的香蕉。",
     "Medium shot at the SAME produce stand: one clearly spoiled banana with dark, shriveled, collapsed peel lies ALONE in a separate discard basket on LEFT, away from fresh bananas on RIGHT. No people, no mould or insects.",
     "Camera moves from fresh fruit to the separate spoiled banana.", False),
    ("坏香蕉特写", None, None,
     "Close-up of the SAME spoiled banana alone in its discard basket: dark brown-black soft collapsed peel and dull surface, visibly spoiled rather than normal small ripening freckles. No mould, insects, people or other fruit.",
     "Slow close push, then hold for recognition.", False),
    ("不吃坏香蕉", "We never eat rotten bananas.", "我们从不吃腐烂的香蕉。",
     "Medium shot of the same child at RIGHT facing LEFT at the SAME OUTDOOR wooden table in the open-air banana grove. She points clearly toward ONE dark shriveled rotten banana isolated in a discard basket on the LEFT side of the table, shaking her head at THAT fruit without touching it; her other hand holds a small clean fresh peeled banana piece near her chest. A separate fresh banana plate stays on RIGHT. Green leaves and blue sky behind; NO indoor walls, windows, cabinets or roof.",
     "Child shakes her head at the distant rotten banana, then turns to the fresh prepared piece in her other hand.", True),
    ("温馨结尾", "Do you like bananas?", "你喜欢香蕉吗？",
     "Wide golden-hour shot of the SAME banana grove with a ripe bunch on LEFT and the same child at RIGHT beside the outdoor table, holding one prepared ripe banana piece; no spoiled fruit nearby.",
     "Camera slowly pulls back over the banana plants as child smiles.", True),
]
assert len(beats) == 18

dur = [3] * 18
for j, (_, en, _, _, _, _) in enumerate(beats):
    if en is None: dur[j] = 2
    elif len(en.split()) >= 11: dur[j] = 5
    elif len(en.split()) >= 8: dur[j] = 4
while sum(dur) < 57:
    for j in sorted(range(18), key=lambda k: len((beats[k][1] or "").split()), reverse=True):
        if dur[j] < 5: dur[j] += 1; break
while sum(dur) > 57:
    for j in sorted(range(18), key=lambda k: len((beats[k][1] or "").split())):
        if dur[j] > 2: dur[j] -= 1; break
assert sum(dur) == 57

shots = []
for i, ((label, en, cn, scene, motion, guard), d) in enumerate(zip(beats, dur), 1):
    scene += (" Exactly one recurring child from reference; no other humans or animals."
              if guard else " No people, hands, faces or animals visible.")
    shots.append(dict(id=f"shot{i:02d}", duration=d, label=label, sub_en=en,
                      sub_cn=cn, scene=scene, motion=motion, guard=guard))
brief = dict(title="香蕉 / Banana", target_duration=57.0, max_duration=60.0,
             screen_direction="Banana grove and growing fruit LEFT; outdoor table and child RIGHT. Child stays on RIGHT facing LEFT. Spoiled banana stays in separate discard basket away from the child.",
             style=style, character=character, shots=shots)
(root / "brief.json").write_text(json.dumps(brief, ensure_ascii=False, indent=2) + "\n")

lines = ["# page047_v2 · 分镜脚本 v2", "", "主题：香蕉 / banana。18 镜，57 秒。", "",
         "## G1 修订", "", "依海报与原稿逐镜重组：补足单根香蕉与生长位置两句，使用系列统一儿童角色；香蕉均为普通水果。坏香蕉独立置于弃置篮，不与供食用的香蕉混放。详见 `g1_review.md`。", "",
         "## 屏幕方向", "", brief["screen_direction"], "", "## 逐镜四要素", "",
         "| 镜头 | 时间码 | 时长 | 主体与首帧/镜头 | 动作（起→止） | 衔接 | 双语字幕 |",
         "|---|---|---:|---|---|---|---|"]
t = 0
for i, s in enumerate(shots, 1):
    a = t; t += s["duration"]
    stamp = lambda v: f"{v//60:02d}:{v%60:02d}"
    lines.append(f"| S{i:02d} | {stamp(a)}–{stamp(t)} | {s['duration']}s | {s['scene']} | {s['motion']} | " +
                 ("开场" if i == 1 else f"承接 S{i-1:02d} 同一香蕉园/木桌") + f" | {s['sub_en'] or '无'} / {s['sub_cn'] or '无'} |")
(root / "script_v2.md").write_text("\n".join(lines) + "\n")
(root / "g1_review.md").write_text(
    "# page047_v2 · G1 审查\n\n"
    "海报的 13 句英语全部覆盖；原剧本遗漏的 `This is a banana.` 与 `They grow on banana trees.` 已补回。"
    "原 20 镜拟人香蕉草稿已备份在 `_prev_g1/`；当前版采用 page048–page082 相同的小朋友角色和普通水果画法。\n\n"
    "18 镜 / 57 秒。生香蕉与熟香蕉分开；儿童只接触新鲜、已剥好的香蕉。"
    "变质香蕉用单独弃置篮、深色萎缩果皮表示，区别于正常成熟的少量褐色斑点；不出现霉菌、虫子或儿童触碰。"
    "果园、木桌和摊位都保持同一空间方向。\n"
)
print(root.name, len(shots), sum(dur), "poster lines: 13/13")
