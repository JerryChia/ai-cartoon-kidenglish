import json
from pathlib import Path

P = Path(__file__).parent
style = ('Hand-painted 2D storybook animation with soft watercolor textures, gentle pencil outlines, warm natural sunlight, lush fruit garden foliage, natural child-friendly colors. Cinematic 16:9 frame. No text, no subtitles, no watermark.')
character = ('One cheerful young child, about six years old, short dark brown bob haircut, round brown eyes, light yellow short-sleeve shirt, blue denim overalls, red canvas shoes; consistent face, clothing and proportions in every shot. Only this child is the recurring character. Fruit is realistic, never anthropomorphic.')

# duration, label, English, Chinese, scene, motion, child visible
data = {
'049': [
 (4,'草莓田开场','Today, let me tell you something about the strawberry.','今天让我来给你们讲讲草莓。','Wide shot of a sunny strawberry patch. One ripe red strawberry hangs under broad leaves near center. No people or animals.','Slow push toward the central berry.',False),
 (3,'一颗草莓','This is a strawberry.','这是一个草莓。','Close-up of the same red strawberry on its low plant with green leafy calyx, centered. No people or animals.','Camera moves gently closer.',False),
 (4,'爱心形状','The strawberry looks like a little heart, very cute.','草莓看起来像一个小爱心，非常可爱。','Macro shot of the whole red strawberry, heart-like outline clear, green calyx on top, attached to its plant. No people or animals.','Berry sways very lightly in a breeze.',False),
 (3,'绿色未熟','When it is not ripe, it is green.','当它没成熟时，是绿色的。','Close-up of an UNRIPE GREEN strawberry hanging from the same low plant, tiny surface seeds visible. No people or animals.','Gentle rack focus to the green berry.',False),
 (3,'成熟红色','It is red when ripe.','它成熟时是红色的。','Close-up of a RIPE RED strawberry immediately beside the green one on the same plant; red berry dominates the frame. No people or animals.','Camera glides from green berry to red berry.',False),
 (4,'春夏成熟','They usually ripen in spring and summer.','它们通常在春天和夏天成熟。','Wide summer strawberry patch under bright sun, green low plants and scattered ripe red berries. No people or animals.','Slow pan across the warm field.',False),
 (3,'矮植株','Strawberries grow on plants.','草莓长在植物上。','Medium close shot of one LOW strawberry plant rooted in soil, leaves above and several berries hanging near the ground. No people or animals.','Camera tilts gently from leaves to berries.',False),
 (2,'采摘草莓',None,None,'Medium close shot of the SAME child on the RIGHT side of the strawberry patch, facing LEFT, reaching toward one ripe red berry on a low plant. One wicker basket beside the child.','Child picks one berry and places it in the basket.',True),
 (2,'闻草莓',None,None,'Medium close shot of the SAME child, facing LEFT, holding the picked red strawberry near the nose, smiling softly. Basket remains nearby.','Child smells the berry and smiles.',True),
 (3,'品尝草莓',None,None,'Medium close shot of the SAME child facing LEFT, holding the strawberry near the mouth in the patch.','Child takes one small bite.',True),
 (3,'多汁甜美','It tastes juicy and sweet.','它尝起来多汁又甜美。','Close-up of the SAME child smiling with the bitten strawberry visible, juicy red flesh glinting in sunlight.','Child smiles with delight.',True),
 (4,'孩子喜欢','Many children like strawberries very much.','许多孩子非常喜欢草莓。','Wide shot in the same strawberry garden: ONLY the SAME child at RIGHT smiles beside a basket full of ripe berries. No other people or animals anywhere, including the background.','Main child looks happily toward the basket.',True),
 (3,'受欢迎','They are one of the most popular fruits.','它们是最受欢迎的水果之一。','Medium shot of several neat baskets full of ripe strawberries on an outdoor wooden picnic table at the edge of the SAME garden. No people or animals.','Camera glides past the abundant baskets.',False),
 (4,'装饰蛋糕','You can make a cake with strawberries.','你可以用草莓做蛋糕。','Medium close shot of a plain white cream cake on the SAME outdoor picnic table, clean red strawberries arranged beside it. The SAME child stands to the RIGHT, facing LEFT, gently placing one strawberry on top. No knife.','Child adds the final strawberry decoration.',True),
 (3,'蛋糕完成','It must be extremely delicious.','它一定极其美味。','Close-up of the finished white cream cake topped with red strawberries on the SAME outdoor table. No people or animals.','Slow orbit around the finished cake.',False),
 (3,'制作草莓汁',None,None,'Medium close shot of ripe strawberries in a clear blender jar on the SAME outdoor table; an adult-operated blender base is safely away from the child. No people, hands or animals visible.','Fruit blends into bright red juice; no child touches the machine.',False),
 (3,'一杯草莓汁','This is a cup of strawberry juice.','这是一杯草莓汁。','Close-up of one clear glass of red strawberry juice with a paper straw on the SAME outdoor table, ripe berries beside it. No people or animals.','Juice surface settles in sunlight.',False),
 (3,'夕阳提问','What does a strawberry look like?','草莓看起来像什么？','Wide golden-hour shot of the SAME strawberry patch and picnic table. The SAME child stands on the RIGHT, facing LEFT, holding the basket; a heart-shaped red strawberry is clearly visible in the foreground.','Camera slowly pulls back as light warms.',True),
],
'050': [
 (4,'芒果树开场','Today, let me tell you something about the mango.','今天让我来给你们讲讲芒果。','Wide shot of a sunny tropical mango orchard. One ripe golden mango hangs from a leafy tree branch near center. No people or animals.','Slow push toward the central fruit.',False),
 (3,'一颗芒果','This is a mango.','这是一个芒果。','Close-up of the SAME golden mango hanging on its tree branch, green leaves around it. No people or animals.','Camera gently moves closer.',False),
 (3,'椭圆形状','It has an oval shape; it is very cute.','它呈椭圆形，非常可爱。','Close-up showing the complete oval outline of the SAME golden mango on its branch, isolated against soft foliage. No people or animals.','Gentle camera drift around the oval fruit.',False),
 (5,'成熟颜色','Ripe mangoes have different colors, such as golden yellow, red and even green.','成熟的芒果有不同的颜色，比如金黄色、红色甚至绿色。','Medium shot of THREE ripe mango varieties on one outdoor wooden table under the SAME tree: golden yellow at LEFT, red-blushed in CENTER, green-skinned at RIGHT. All are whole, similar size. No people or animals.','Camera pans left to right across the three skin colors.',False),
 (2,'挂在树上',None,None,'Low-angle wide shot up into the SAME mango tree canopy, several golden ripe mangoes hanging from branches. No people or animals.','Leaves sway gently.',False),
 (2,'采摘芒果',None,None,'Medium shot of the SAME child standing safely on ground at the RIGHT side of the tree, facing LEFT, holding one already-picked golden mango. Outdoor wooden table is nearby at RIGHT. No ladder.','Child brings the mango to the nearby table.',True),
 (5,'处理外皮','You should peel the skin of a mango if you want to eat it.','如果你想吃芒果，你应该剥开它的外皮。','Close-up on the SAME wooden table of the ripe mango already partly peeled, golden flesh showing; peel curls beside it. A safe fruit knife rests far away. No humans, hands, faces or animals visible.','An offscreen adult finishes peeling and sets the knife aside.',False),
 (3,'金黄果肉','The flesh is golden and soft.','果肉是金黄色的且柔软。','Macro shot of soft golden mango flesh cut into neat cubes on a small plate on the SAME table. No people or animals.','Soft light glints on the fruit.',False),
 (2,'咬一口',None,None,'Medium close shot of the SAME child seated at the tree-side table, facing LEFT, holding one safely prepared mango cube on a small fork near the mouth.','Child takes one bite.',True),
 (3,'甜又多汁','Take a bite, it is sweet and juicy.','咬一口，它又甜又多汁。','Close-up of the SAME child smiling with a plate of golden mango cubes, one juicy piece visible, facing LEFT.','Child smiles and nods.',True),
 (4,'坚硬果核','Mango has a pit inside; it is very hard.','芒果里面有个果核，它非常硬。','Close-up of one mango half on the SAME table, large flat fibrous hard pit clearly visible in the center, golden flesh around it. No people or animals.','Camera gently pushes toward the pit.',False),
 (3,'热带果园','Mango is a kind of tropical fruit.','芒果是一种热带水果。','Wide establishing shot of the SAME lush mango orchard in warm sunlight, many trees receding into the distance. No people or animals.','Slow pan across the orchard.',False),
 (3,'制作果汁',None,None,'Medium close shot of golden mango cubes in a clear blender jar on the SAME tree-side outdoor table, blender base safely out of child reach. No humans, hands or animals visible.','Mango blends into smooth yellow juice.',False),
 (3,'一杯芒果汁','This is a cup of mango juice.','这是一杯芒果汁。','Close-up of one clear glass filled with golden mango juice and a paper straw on the SAME outdoor table, mango cubes beside it. No people or animals.','Juice surface gently settles.',False),
 (3,'制作冰激凌','You can make ice cream with mangoes.','你可以用芒果做冰激凌。','Medium close shot of prepared golden mango ice cream mixture in a chilled metal bowl and a small finished scoop beside it on the SAME outdoor table; no machinery or hands visible. No people or animals.','Camera reveals the finished scoop beside the mixture.',False),
 (3,'芒果冰激凌','That must be extremely delicious.','那一定美味极了。','Close-up of a finished scoop of golden mango ice cream in a small glass dessert bowl with mango cubes, on the SAME outdoor table. No people or animals.','Slow camera push toward the dessert.',False),
 (3,'小朋友品尝',None,None,'Medium close shot of the SAME child seated at the outdoor table, facing LEFT, holding a spoonful of mango ice cream near the mouth; glass dessert bowl on table.','Child tastes one spoonful and smiles.',True),
 (3,'夕阳提问','What is hard inside a mango?','芒果里面什么东西硬硬的？','Wide golden-hour shot of the SAME mango tree and outdoor table. The SAME child stands at RIGHT facing LEFT; on the table a cut mango half clearly shows its large pit.','Camera slowly pulls back into warm sunset.',True),
]}

for num, rows in data.items():
    root = P / f'page{num}'
    assert len(rows) == 18
    assert sum(r[0] for r in rows) == 57
    elapsed = 0
    shots = []
    lines = [f'# page{num} · 分镜脚本 v2', '', '## 审查与修订', '',
             '海报全部英语句子均有镜头落点；保留 18 镜、57 秒。固定 page048 同一位小朋友作系列角色，减少人物突然出现。所有制作和品尝活动集中在果园旁同一张户外木桌，结尾用暖光过渡到夕阳。复杂制作过程拆成静态首帧与简单镜内动作。',
             '', '## 屏幕方向', '', '果园与果树在画面左侧，户外木桌在右侧；小朋友在右侧并朝左看。',
             '', '## 逐镜四要素', '', '| 镜头 | 时间码 | 时长 | 主体/首帧与景别 | 动作 | 衔接 | 台词 |', '|---|---|---:|---|---|---|---|']
    for i,(dur,label,en,cn,scene,motion,guard) in enumerate(rows,1):
        sid=f'shot{i:02d}'
        shots.append(dict(id=sid,duration=dur,label=label,sub_en=en,sub_cn=cn,scene=scene,motion=motion,guard=guard))
        start=elapsed;elapsed+=dur
        t=lambda v:f'{v//60:02d}:{v%60:02d}'
        link='开场' if i==1 else f'接 S{i-1:02d} 的同一果园、果实或木桌'
        lines.append(f'| S{i:02d} | {t(start)}–{t(elapsed)} | {dur}s | {label}：{scene} | {motion} | {link} | {en or "无"} / {cn or "无"} |')
    brief=dict(title=('草莓 / Strawberry' if num=='049' else '芒果 / Mango'),target_duration=57.0,max_duration=60.0,screen_direction='Orchard/plant LEFT, outdoor table RIGHT; child stays RIGHT and faces LEFT.',style=style,character=character,shots=shots)
    (root/'brief.json').write_text(json.dumps(brief,ensure_ascii=False,indent=2)+'\n')
    (root/'script_v2.md').write_text('\n'.join(lines)+'\n')
    (root/'g1_review.md').write_text(f'# page{num} · G1 审查\n\n已核对海报与原剧本，修订结果见 `script_v2.md` 和 `brief.json`。18 镜、57 秒。\n\n'+('原稿从草莓田突然跳到水果摊和厨房，改为同一草莓园及园旁木桌；孩子群像改为背景配角，固定系列小朋友为主角。春夏成熟采用“通常”措辞，具体季节会因地区和品种不同。' if num=='049' else '原稿的芒果颜色句较长，分配 5 秒；剥皮句分配 5 秒。剥皮和果汁制作由画面外成人完成，儿童不接触刀具与机器；冰激凌制作改为准备好混合物和成品，避免 3 秒内完成冷冻的不合理动作。')+'\n')
    print(f'page{num}: {len(shots)} shots, {elapsed}s')
