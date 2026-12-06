"""Prepare poster-backed G1 briefs for pages 071–082, one page per invocation."""
import json
import re
import sys
from pathlib import Path

P = Path(__file__).parent
n = int(sys.argv[1])
assert 71 <= n <= 82
root = P / f"page{n:03d}"
source = (root / "script.md").read_text()

topics = {
    71: ("lychee", "荔枝", "lychee orchard"),
    72: ("Hami melon", "哈密瓜", "melon field"),
    73: ("dragon fruit", "火龙果", "dragon-fruit cactus garden"),
    74: ("raisin", "葡萄干", "grape vineyard and drying table"),
    75: ("tangerine", "橘子", "tangerine orchard"),
    76: ("grapefruit", "西柚", "grapefruit orchard"),
    77: ("coconut", "椰子", "coconut grove"),
    78: ("papaya", "木瓜", "papaya grove"),
    79: ("star fruit", "杨桃", "star-fruit orchard"),
    80: ("lime", "酸橙", "lime orchard"),
    81: ("mangosteen", "山竹", "mangosteen orchard"),
    82: ("carrot", "胡萝卜", "carrot garden"),
}
fruit, cn, place = topics[n]

# Each phrase is the static first frame, in script order. Cutting, cracking and
# heat occur before the frame; the child only handles prepared, safe food.
plans = {
71: ["red lychee clusters hanging from leafy branches", "one ripe red lychee on a branch", "close texture of red bumpy lychee shell", "macro detail of bumpy red lychee skin", "round lychee cluster beside leaves", "lychee-laden tree in the orchard", "one harvested lychee in a basket below the tree", "already peeled lychee on a plate, shell beside it", "translucent white lychee flesh on the plate", "prepared pitted lychee pieces ready to taste", "child tasting one pitted lychee piece", "lychee half revealing a large glossy brown pit, away from flesh", "pit resting separately from edible flesh on two dishes", "a cup of prepared lychee juice, no blender or appliance", "clear lychee juice in a small cup", "child sipping prepared lychee juice from the cup", "child showing a plate of pitted lychee pieces", "sunset orchard with lychee clusters and child safely under clear sky"],
72: ["oval net-skinned Hami melon growing among vines", "one oval Hami melon on the field-side table", "oval melon silhouette on the table", "melon beside one ordinary egg for size comparison", "melon beside a simple landscape picture of Hami, no writing", "net-skinned Hami melon beside a similar cantaloupe, two distinct melons", "harvested melon resting in a basket beside its vine", "melon already cut into two halves by an offscreen adult, no knife", "open melon half with many seeds in the center", "seeds in a separate bowl beside hollowed melon half", "prepared melon slices on a plate, no knife", "one orange-fleshed Hami melon wedge on the plate", "child about to taste a seedless melon wedge", "child enjoying a sweet juicy melon wedge", "another prepared melon slice offered on a plate", "several melon wedges arranged for sharing, only one child visible", "child holding one seedless melon wedge", "sunset melon field with vines and child"],
73: ["red dragon fruits growing on climbing cactus stems, not a tree", "one red-skinned dragon fruit on a cactus stem", "red dragon fruit with green bracts in sunlight", "red-skinned pitayas on cactus stems", "macro detail of red skin and green bracts", "yellow-skinned dragon fruit beside red-skinned one", "red and yellow dragon fruits on the same table", "one harvested red dragon fruit in a basket below cactus", "dragon fruit already cut in half, no knife or people", "white flesh with tiny black edible seeds in red skin", "red flesh with tiny black edible seeds in red skin", "spoonful of white dragon-fruit flesh on a dish", "spoonful of red dragon-fruit flesh on a dish", "prepared white and red dragon-fruit pieces on a plate", "pink dragon-fruit juice in a cup, no blender", "finished pink dragon-fruit juice on the table", "child sipping prepared dragon-fruit juice", "sunset view of cactus stems bearing dragon fruits and child"],
74: ["grape clusters growing on vineyard vines", "a bunch of grapes harvested from the vine", "close-up of seedless grape flesh cut open by adult, no knife", "fresh grapes and finished raisins side by side", "clean grapes spread on a protected drying tray", "grapes drying in warm sunlight on a clean covered tray", "alternative drying method: grape clusters hanging in ventilated drying room", "air moving through grapes in shaded drying room", "grapes at different stages of drying, no numbered calendar", "dried grapes resting in a clean food-safe container", "finished raisins in an airtight storage jar", "raisins separated from dry stems on a clean tray", "small bowl of wrinkled brown raisins", "child eating a few ready-to-eat raisins at a table", "child smiling at the sweet raisins", "raisin cookies, cake and breakfast cereal on one table", "child holding a little bowl of raisins", "sunset vineyard with grapes on vines and child"],
75: ["bright orange tangerines hanging on a tree", "one tangerine among green leaves", "tangerine beside an orange and lemon on the orchard table", "tangerines growing on leafy branches", "small round tangerine beside a larger orange", "macro of bright orange tangerine skin", "close-up of a green tangerine leaf", "close-up of tangerine stem attached to fruit", "macro of peel texture on whole tangerine", "partly peeled tangerine beside thicker-skinned orange", "peel already removed from a tangerine on a plate", "separate juicy tangerine segments on a plate", "child tasting a seed-free tangerine segment", "one segment cut open revealing a small seed, away from edible pieces", "small seed removed from segments on separate dish", "prepared tangerine segments arranged on a plate for sharing", "child holding and eating a seed-free tangerine segment", "sunset tangerine orchard and child"],
76: ["large yellow pomelo hanging on a tree", "one large round yellow pomelo in the orchard", "large pomelo beside small apple for scale", "pomelo already cut open showing thick rind, no knife", "macro of yellow pomelo rind", "green leaf beside hanging pomelo", "short stem above hanging pomelo", "pomelo already opened by an adult, juicy segments inside", "large pomelo halves with visible juicy segments", "close-up of pale pomelo flesh", "separate pomelo segments in opened fruit", "thick rind removed and placed beside edible segments", "white membrane removed from a pomelo segment on plate", "prepared membrane-free pomelo segment on a plate", "child tasting one prepared pomelo segment", "several prepared pomelo segments arranged for sharing", "child eating a peeled pomelo segment", "sunset pomelo orchard and child"],
77: ["coconuts high in tall palms above a clear empty ground", "one harvested brown coconut resting safely on a low table", "round coconut beside an apple for size", "tall coconut palms in a warm tropical grove, no people underneath", "macro of rough hard brown coconut shell", "close-up of long green coconut palm leaf", "harvested coconut safely in a basket, adult harvest offscreen", "coconut already opened by an adult, no hammer or tools", "white coconut flesh lining opened shell", "macro detail of white coconut flesh in shell", "prepared white coconut pieces on a plate", "clear coconut water already poured into a cup", "cup of clear coconut water on the table", "child drinking coconut water from a clean cup", "child smiling at mildly sweet coconut water", "prepared coconut pieces and cups for sharing", "child drinking from a cup under a shaded canopy, far from palms", "sunset coconut grove, child safely at a distant table"],
78: ["papayas attached around the trunk of a papaya plant", "one large papaya on the grove-side table", "papaya beside mango and coconut on the table", "large oval papaya silhouette on table", "papayas growing around a tall papaya plant trunk", "ripe yellow-orange papaya and greener unripe papaya side by side", "harvested ripe papaya resting in a basket", "papaya already cut open by adult, no knife", "orange papaya half with a central cluster of black seeds", "macro of black papaya seeds in central cavity", "macro of orange papaya flesh, seeds separate", "soft ripe papaya flesh on a clean plate", "child tasting a seed-free ripe papaya piece", "child smiling beside a plate of papaya", "prepared papaya pieces, smoothie and fruit salad together", "prepared papaya pieces on a plate for sharing", "child holding one seed-free papaya piece", "sunset papaya grove and child"],
79: ["yellow-green star fruit hanging on tree branches", "one whole five-ridged star fruit on branch", "star fruit already cut crosswise by adult, no knife", "star-shaped cross-section of star fruit on table", "five-pointed star-fruit slices beside whole fruit", "yellow-green ripe star fruit on the table", "macro of smooth glossy star-fruit skin", "close-up of short star-fruit stem", "macro of thin edible star-fruit skin", "harvested star fruit in a basket beneath tree", "prepared washed star-fruit slice on a plate", "child tasting one prepared star-fruit slice", "child smiling at its sweet-tart flavor", "translucent star-fruit flesh in a slice", "fresh washed star-fruit slices on plate", "star-shaped star-fruit slices in a fruit salad", "child holding a washed star-shaped slice", "sunset star-fruit orchard and child"],
80: ["small green limes growing on a leafy tree", "one round green lime on a branch", "small green lime beside a larger orange for scale", "close-up of stem on green lime", "close-up of lime leaf beside fruit", "child smelling a whole washed lime", "whole lime beside subtle scent wisps, no face on fruit", "macro of green lime peel", "lime wedges on a plate, child observing rather than biting", "lime already cut and squeezed by adult, no knife", "clear lime juice mixed with water in a glass", "a glass of lime water with a lime slice", "lime water on a shaded outdoor table in warm weather", "child drinking diluted lime water from a glass", "finished cooked fish with lime wedge on the side", "fresh salad with a little lime juice dressing", "child sipping diluted lime water", "sunset lime orchard and child"],
81: ["purple mangosteens growing on warm-climate trees", "one small round purple mangosteen on branch", "mangosteen tree in warm sunshine", "mangosteens at a small produce stand beside grove", "small round mangosteen beside an apple for scale", "macro of thick purple mangosteen rind", "close-up of thick purple shell", "close-up of green stalk and calyx above fruit", "mangosteen already opened by adult, white segments inside", "white edible segments inside opened purple rind", "white mangosteen segments beside pale flower petals for shape comparison", "separate white mangosteen segments on plate", "child tasting one prepared seed-free segment", "child smiling after tasting a sweet segment", "another opened mangosteen on table, segments prepared", "white segments arranged on a plate for sharing", "child holding a prepared mangosteen segment", "sunset mangosteen orchard and child"],
82: ["green carrot tops emerging from garden soil", "one long orange carrot on garden table", "whole orange carrot with green top on table", "soil cross-section showing orange carrot roots underground and green tops above", "child gently lifting one carrot from loose garden soil", "close-up of green stems above the carrot root", "macro of thin orange carrot skin", "washed thin carrot sticks ready to eat", "child eating a small washed thin carrot stick", "carrots beside varied colorful vegetables, no letter labels", "balanced meal with carrots under a normal evening lamp, no superhuman vision", "carrot already cut into small pieces by adult, no knife", "round carrot slices on a plate", "fine carrot shreds on a plate", "small carrot cubes on a plate", "finished warm carrot soup in a bowl, no hot stove", "child eating a cooled small carrot piece", "sunset carrot garden, green tops visible and child"],
}
assert len(plans[n]) == 18
if n == 76:
    plans[76] = [
        "round orange-yellow grapefruits hanging on trees",
        "one round grapefruit with orange-yellow rind on the orchard table",
        "a grapefruit beside a smaller apple for scale",
        "grapefruit already cut open showing its rind and pink-red juicy flesh, no knife",
        "macro of orange-yellow grapefruit rind",
        "green leaf beside a hanging grapefruit",
        "short stem above a hanging grapefruit",
        "grapefruit already opened by an adult, pink-red juicy segments inside",
        "two grapefruit halves showing pink-red juicy segments",
        "close-up of pink-red grapefruit flesh",
        "separate pink-red grapefruit segments in opened fruit",
        "rind removed and placed beside edible pink-red grapefruit segments",
        "white membrane removed from a pink-red grapefruit segment on a plate",
        "prepared membrane-free pink-red grapefruit segment on a plate",
        "child tasting one prepared pink-red grapefruit segment",
        "several prepared pink-red grapefruit segments arranged for sharing",
        "child eating a peeled pink-red grapefruit segment",
        "sunset grapefruit orchard with child safely beside an outdoor table",
    ]

children = {
    71:{11,16,17,18},72:{13,14,15,16,17,18},73:{17,18},74:{14,15,17,18},
    75:{13,17,18},76:{15,17,18},77:{14,15,17,18},78:{13,14,17,18},
    79:{12,13,17,18},80:{6,14,17,18},81:{13,14,17,18},82:{5,9,17,18},
}
captions = {
    71:{10:("Enjoy the lychee flesh without the pit.","去掉果核后享用荔枝果肉。"),13:("Put the pit aside before eating.","吃之前先把果核放到一边。")},
    72:{5:("Hami melon takes its name from Hami in Xinjiang, China.","哈密瓜得名于中国新疆的哈密。"),6:("Hami melon is a type of muskmelon.","哈密瓜是甜瓜的一种。"),8:("An adult can cut it in two.","大人可以把它切成两半。"),10:("We scoop out the seeds before eating.","吃之前先把籽舀出来。"),11:("An adult can cut it into slices.","大人可以把它切成片。")},
    73:{1:("Today, let's talk about dragon fruit.","今天，让我们谈谈火龙果。"),4:("Many dragon fruits have red skin.","许多火龙果有红色的皮。"),6:("Some dragon fruits have bright yellow skin and white flesh.","有些火龙果有亮黄色的皮和白色果肉。"),13:("Red flesh is bright and can taste sweet.","红色果肉颜色鲜艳，也可能很甜。"),18:("What colors can dragon fruit flesh be?","火龙果的果肉可能是什么颜色？")},
    74:{1:("Today, let's talk about raisins.","今天，让我们谈谈葡萄干。"),5:("One way to make raisins is to dry grapes in the sun.","制作葡萄干的一种方法是在太阳下晒葡萄。"),7:("Grapes can also dry in a ventilated room.","葡萄也可以在通风的房间里风干。"),9:("Drying time depends on the method and weather.","干燥时间取决于方法和天气。"),10:("Keep dried grapes in a clean container.","把干葡萄放进干净的容器里。"),11:("Store finished raisins in a closed container.","把做好的葡萄干装进密封容器。")},
    75:{15:("If you find a seed, remove it before eating.","如果发现籽，吃之前先去掉。")},
    76:{1:("Today, let's talk about the grapefruit.","今天，让我们来谈谈西柚。"),2:("A grapefruit is a big, round citrus fruit.","西柚是一种又大又圆的柑橘类水果。"),4:("It has a thick rind.","它有一层较厚的果皮。"),8:("An adult can open it to show the juicy segments.","大人可以剥开它，露出多汁的果瓣。"),12:("We remove the rind.","我们剥掉果皮。"),13:("Peel away the white membrane from each segment.","把每瓣上的白色薄膜剥掉。"),15:("A grapefruit can taste sweet and a little tart.","西柚可能尝起来甜中带一点酸。"),18:("How does a grapefruit taste?","西柚尝起来是什么味道？")},
    77:{8:("An adult can open the hard shell.","大人可以打开坚硬的椰壳。"),11:("The white coconut flesh has a pleasant taste.","白色椰肉味道很好。"),15:("Coconut water can taste mildly sweet.","椰子水可能有淡淡的甜味。")},
    78:{5:("Papayas grow on tall papaya plants.","木瓜长在高大的木瓜植株上。"),6:("A ripe papaya is often yellow or orange outside.","成熟木瓜的外皮通常是黄色或橙色。")},
    79:{12:("Take a bite; it can be juicy and sweet.","咬一口，它可能多汁又甜。")},
    80:{11:("Add a little lime juice to water to make lime water.","在水里加一点酸橙汁，做成酸橙水。"),12:("This is a glass of lime water.","这是一杯酸橙水。"),17:("The child enjoys diluted lime water.","小朋友喝调淡的酸橙水。")},
    81:{13:("The white segments are soft and sweet.","白色的果瓣柔软香甜。")},
    82:{6:("These are the green carrot stems.","这些是胡萝卜的绿色茎。"),8:("We can eat washed carrots raw.","我们可以生吃洗净的胡萝卜。"),10:("Carrots contain beta-carotene, which our bodies can turn into vitamin A.","胡萝卜含有β-胡萝卜素，身体可将其转化为维生素A。"),11:("Vitamin A helps our eyes work normally.","维生素A有助于眼睛正常工作。"),15:("These are diced carrots.","这些是胡萝卜丁。")},
}

sections = list(re.finditer(r"### S(\d\d) ([^\n]+)(.*?)(?=\n---|\Z)", source, re.S))
assert len(sections) == 18
shots = []
for m in sections:
    i = int(m.group(1))
    title = m.group(2).split("(")[0].strip()
    title = {
        (72, 6): "甜瓜类别",
        (74, 9): "干燥时间", (74, 10): "清洁保存", (74, 11): "密封保存",
        (80, 11): "酸橙水", (80, 12): "酸橙水",
        (82, 10): "β-胡萝卜素", (82, 11): "正常视力",
    }.get((n, i), title)
    body = m.group(3)
    cap = re.search(r"\*\*字幕\*\*：([^\n]+)", body)
    subtitle = cap.group(1).strip() if cap else ""
    if subtitle.startswith("无") or not subtitle:
        en = cnsub = None
    else:
        x = re.search(r"[\u4e00-\u9fff]", subtitle)
        en = subtitle[:x.start()].strip() if x else subtitle
        cnsub = subtitle[x.start():].strip() if x else ""
    if i in captions.get(n, {}):
        en, cnsub = captions[n][i]
    guard = i in children[n]
    subject = plans[n][i-1]
    lens = "Wide shot" if i in {1, 18} else "Macro shot" if i in {4, 6, 7, 9, 10} and not guard else "Medium shot" if guard else "Close-up"
    table = " at the same outdoor wooden table" if i not in {1, 2, 5, 6, 18} else ""
    scene = f"{lens} in the SAME {place}{table}: {subject}. "
    if guard:
        scene += "Exactly one recurring child from the reference, on RIGHT facing LEFT; no other people or animals."
    else:
        scene += "No people, hands, faces or animals visible."
    shots.append(dict(id=f"shot{i:02d}", label=title, sub_en=en, sub_cn=cnsub,
                      scene=scene, motion="Gentle slow push-in; subject stays in place; finish on a clear readable pose.", guard=guard))

dur = [2 if not s["sub_en"] else 5 if len(s["sub_en"].split()) >= 15 else 4 if len(s["sub_en"].split()) >= 9 else 3 for s in shots]
while sum(dur) < 57:
    for j in sorted(range(18), key=lambda j: len((shots[j]["sub_en"] or "").split()), reverse=True):
        if dur[j] < 5: dur[j] += 1; break
while sum(dur) > 57:
    for j in sorted(range(18), key=lambda j: len((shots[j]["sub_en"] or "").split())):
        if dur[j] > 2: dur[j] -= 1; break
for s, d in zip(shots, dur): s["duration"] = d
assert sum(dur) == 57

brief = dict(title=f"{cn} / {fruit.title()}", target_duration=57.0, max_duration=60.0,
             screen_direction=f"{place} and growing plants on LEFT; outdoor preparation table on RIGHT; child stays RIGHT and faces LEFT.",
             style="Hand-painted 2D watercolor storybook animation, gentle pencil outlines, warm natural sunlight, natural child-friendly colors, cinematic 16:9 frame. No text, no subtitles, no watermark.",
             character="Exactly one recurring child from the reference image: about six years old, short dark brown bob haircut, round brown eyes, light yellow short-sleeve shirt, blue denim overalls, red canvas shoes. Consistent face, clothing and proportions. Fruit is realistic and never anthropomorphic.", shots=shots)
(root / "brief.json").write_text(json.dumps(brief, ensure_ascii=False, indent=2) + "\n")

lines = [f"# page{n:03d} · 分镜脚本 v2", "", f"主题：{cn} / {fruit}。18 镜，57 秒。", "",
         "## G1 修订", "", "海报与原剧本逐镜核对；事实和安全性修订见 `g1_review.md`。固定单一儿童角色和同一产地/户外桌面。", "",
         "## 屏幕方向", "", brief["screen_direction"], "", "## 逐镜四要素", "",
         "| 镜头 | 时间码 | 时长 | 主体与首帧/镜头 | 动作（起→止） | 衔接 | 双语字幕 |",
         "|---|---|---:|---|---|---|---|"]
t = 0
for i, s in enumerate(shots, 1):
    a = t; t += s["duration"]
    stamp = lambda v: f"{v//60:02d}:{v%60:02d}"
    lines.append(f"| S{i:02d} | {stamp(a)}–{stamp(t)} | {s['duration']}s | {s['scene']} | {s['motion']} | " +
                 ("开场" if i == 1 else f"承接 S{i-1:02d} 同一场地/物件") + f" | {s['sub_en'] or '无'} / {s['sub_cn'] or '无'} |")
(root / "script_v2.md").write_text("\n".join(lines) + "\n")

notes = {
    71:"荔枝果核与可食果肉分开；儿童只尝去核果肉，避免以吐核为示范。",
    72:"‘新疆省’改为新疆；哈密瓜归为甜瓜，不与所有 cantaloupe 等同；切瓜由画面外成人完成。",
    73:"火龙果生在攀援仙人掌茎上，不画在普通树枝；黄皮品种与红皮品种、红白果肉分别说明，不断言红肉一定更甜。",
    74:"晒干与通风风干是可选方法，不是必须连续步骤；去掉固定55天及堆积2–3周的误导性时间；强调清洁干燥与密封存放。",
    75:"橘子籽在食用前取出，儿童不演示吐籽；全片保持单一角色。",
    76:"海报英文与粉红色果肉图片对应 grapefruit，中文‘柚子’容易误指 pomelo；本页中文统一修订为‘西柚’，与海报英文和画面一致。保留果皮、果瓣知识点。",
    77:"椰子高树采摘及硬壳开壳由画面外成人完成；儿童在远离落果区域的桌边饮用杯中的椰子水。",
    78:"木瓜植株写成 papaya plant；成熟外皮多为黄/橙；去籽和切开由画面外成人完成。",
    79:"横切后的星形与纵向棱脊分镜展示；清洗切片由画面外成人完成，口味表述保留个体差异。",
    80:"仅酸橙汁加水是 lime water，不写成汽水；儿童喝调淡饮品，避免直接咬极酸果肉。",
    81:"白色果瓣与紫色厚壳区分；儿童只吃处理好的果瓣，避免果核误入。",
    82:"删除‘吃胡萝卜能在夜里看得更清楚’的夸大效果；改为β-胡萝卜素转化维生素A、支持正常视力；生吃先洗净并切成适合儿童的小条，刀具由成人处理。",
}
(root / "g1_review.md").write_text(f"# page{n:03d} · G1 审查\n\n{notes[n]}\n\n18 镜 / 57 秒；`script_v2.md` 与 `brief.json` 已生成。\n")
print(root.name, len(shots), sum(dur), notes[n])
