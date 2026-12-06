"""Prepare one requested fruit page at a time from its poster-backed draft."""
import json
import re
import sys
from pathlib import Path

P = Path(__file__).parent
num = int(sys.argv[1])
assert 61 <= num <= 70
root = P / f'page{num:03d}'
source = (root / 'script.md').read_text()
style = ('Hand-painted 2D watercolor storybook animation, gentle pencil outlines, warm natural sunlight, natural child-friendly colors, cinematic 16:9 frame. No text, no subtitles, no watermark.')
character = ('Exactly one recurring child from the reference image: about six years old, short dark brown bob haircut, round brown eyes, light yellow short-sleeve shirt, blue denim overalls, red canvas shoes. Consistent face, clothing and proportions. Fruit is realistic and never anthropomorphic.')
names = {61:('durian','榴莲','durian orchard'),62:('broccoli','西兰花','vegetable garden'),63:('cucumber','黄瓜','cucumber garden'),64:('tomato','西红柿','tomato garden'),65:('potato','土豆','potato field'),66:('avocado','牛油果','avocado orchard'),67:('eggplant','茄子','eggplant garden'),68:('spinach','菠菜','spinach garden'),69:('corn','玉米','corn field'),70:('sweet potato','地瓜','sweet potato field')}
fruit,cnfruit,place=names[num]

# Scenes where the single recurring child should be visible. Other scenes are fruit or prop shots.
child_shots={
 61:{11,12,17,18},62:{9,15,16,17,18},
 63:{8,9,10,12,17,18},64:{7,8,9,10,11,15,17,18},
 65:{6,7,14,15,17,18},66:{6,9,10,11,17,18},
 67:{7,15,17,18},68:{7,11,14,15,16,17,18},
 69:{6,8,14,17,18},70:{7,10,17,18}}

# Corrections to the original draft. Poster wording is kept unless it is missing,
# factually wrong, or would give children an unsafe instruction.
captions={
 61:{6:('Picking durians takes care and skill.','采摘榴莲需要小心和技巧。'),7:('Durian is a very special fruit.','榴莲是一种很特别的水果。'),9:('Inside a durian is soft, sweet flesh.','榴莲里面是柔软香甜的果肉。')},
 62:{6:('The lower part is the broccoli stalk.','下面的部分是西兰花的茎。'),8:('We can cook broccoli and enjoy it.','我们可以把西兰花煮熟后享用。'),10:('We can add cooked broccoli to a salad.','我们可以把煮熟的西兰花加入沙拉。'),13:('Broccoli is a nutritious vegetable.','西兰花是一种营养丰富的蔬菜。')},
 63:{7:('Wash a cucumber before eating it.','吃黄瓜前先洗干净。'),11:('Cucumbers contain a lot of water.','黄瓜含有很多水分。'),13:('A cucumber is an interesting vegetable.','黄瓜是一种有趣的蔬菜。')},
 64:{11:('A tomato is a fruit we often eat as a vegetable.','西红柿是常当蔬菜吃的水果。'),15:('We can dip French fries in ketchup.','我们可以用薯条蘸番茄酱。'),16:('This is a plate of tomato and egg stir-fry.','这是一盘西红柿炒鸡蛋。')},
 65:{8:('We can boil potatoes.','我们可以煮土豆。'),9:('We can bake potatoes.','我们可以烤土豆。'),10:('We can mash potatoes.','我们可以把土豆捣成泥。'),11:('We can also make fries and chips.','我们还可以制作薯条和薯片。'),18:('Where do potatoes grow?','土豆生长在哪里？')},
 66:{8:('Inside an avocado is soft, green flesh.','牛油果里面是柔软的绿色果肉。'),16:('Avocados contain useful nutrients.','牛油果含有有益的营养。')},
 67:{8:('In British English, eggplant is also called aubergine.','在英式英语中，茄子也叫 aubergine。'),13:('Eggplants contain useful nutrients.','茄子含有有益的营养。'),14:('Eggplant can be part of a healthy meal.','茄子可以是一顿健康餐食的一部分。')},
 68:{9:('We can make spinach and egg soup.','我们可以做菠菜鸡蛋汤。'),10:('We can add washed spinach to a salad.','我们可以把洗净的菠菜加入沙拉。'),11:('This is a bowl of spinach and egg soup.','这是一碗菠菜鸡蛋汤。'),13:('Spinach has nutrients that help us stay healthy.','菠菜含有帮助我们保持健康的营养。'),18:('What color are spinach leaves?','菠菜叶子是什么颜色的？')},
 69:{2:('This is corn on the cob.','这是一根玉米棒。'),7:('We can boil corn on the cob.','我们可以煮玉米棒。'),10:('These are corn kernels.','这些是玉米粒。'),11:('A special kind of corn makes popcorn.','一种专用玉米可以做爆米花。'),12:('When popcorn kernels are heated, they pop.','爆米花玉米粒加热后会爆开。'),15:('Corn contains useful nutrients.','玉米含有有益的营养。')},
 70:{5:('A sweet potato is a root vegetable.','地瓜是一种根类蔬菜。'),9:('This is a roasted sweet potato.','这是一个烤地瓜。'),16:('Sweet potatoes contain useful nutrients.','地瓜含有有益的营养。')},
}

# Overrides anchor a visually safe and coherent first frame where the draft's
# action is overloaded, spatially discontinuous, or factually incorrect.
scenes={
 61:{3:'Close-up of ONE spiky durian hanging on its tree, hedgehog-like outline but no actual hedgehog or other animal.',
     6:'Wide view of high durian tree with a secure harvest net catching one ripe durian; adult harvesters are offscreen. No people or animals visible.',
     7:'Close-up of one harvested durian resting safely inside a thick basket below the tree. No people or animals.',
     8:'Close-up of a durian ALREADY opened by an offscreen adult on the orchard-side table; cream-yellow flesh visible, spiky shell safely away. No knife, hands or people.',
     9:'Macro shot of soft golden-yellow durian flesh inside the already opened shell on the SAME orchard-side table. No people.',
     11:'Medium close shot of the same child smelling a small prepared piece of durian on a plate, not touching the spiky shell.',
     12:'Medium close shot of the same child tasting one small spoonful of soft durian flesh, spiky shell far away.',
     13:'Close-up of durian flesh on a plate with gentle scent wisps, suggesting its strong smell. No people, faces or animals.',
     14:'Close-up of durian flesh and its spiky shell on separate plates; scent wisps hint that some people dislike the smell. No people.',
     15:'Close-up of prepared durian flesh and cheese arranged on an unbaked pizza crust on the SAME outdoor table; no oven, hands or people.',
     16:'Close-up of a finished golden durian pizza on the SAME outdoor table. No people.',
     17:'Medium shot of the same child smiling at a slice of finished durian pizza at the orchard-side table; spiky fruit is far away.',
     18:'Wide golden-hour durian orchard, fruit high in the trees and the same child at RIGHT on the ground, safely away from falling fruit.'},
 62:{1:'Wide view of green broccoli heads growing close to the ground in the same vegetable garden. No people or animals.',
     5:'Macro shot of the bumpy dark-green CROWN of one broccoli head on the garden table; no people.',
     6:'Close-up of the thick pale-green STALK beneath the broccoli crown on the same table; no people.',
     7:'Close-up of a freshly harvested head of broccoli resting in a basket beside its garden bed; no hands or people.',
     8:'Close-up of cooked broccoli florets in a bowl on the garden-side table, gently steaming; hot pot and children absent.',
     9:'Medium close shot of the same child tasting one cooled cooked broccoli floret at the garden-side table.',
     10:'Close-up of cooked and cooled broccoli florets beside tomatoes and cucumber in a salad bowl on the SAME table. No people.',
     11:'Close-up of a finished mixed salad of cooked broccoli, cucumber and tomato on the SAME table. No people.',
     12:'Close-up of a colorful finished plate of broccoli salad on the SAME table. No people.',
     13:'Close-up of fresh broccoli beside a finished salad on the SAME table; no cartoon health icons, text or people.',
     14:'Close-up of green broccoli crown and stalk on the SAME table, plain natural food image, no vitamin lettering or people.',
     15:'Medium close shot of the same child eating cooled broccoli salad at the garden-side table.',
     16:'Medium shot of the same child smiling and giving a thumbs-up beside a plate of broccoli salad.',
     17:'Medium close shot of the same child tasting a cooked broccoli floret with a fork, seated at the SAME table.'},
 63:{5:'Wide shot of long green cucumbers hanging from a climbing vine trellis in the same garden. No people.',
     6:'Close-up of one harvested cucumber in a garden basket beside the vine; no hands or people.',
     7:'Close-up of one cucumber under a clean stream of water at the garden-side wash station; no hands or people.',
     8:'Medium close shot of the same child at the garden table biting one washed cucumber piece; no unwashed produce.',
     9:'Close-up of the same child smiling after tasting crisp washed cucumber slices at the garden table.',
     10:'Medium close shot of the same child holding one washed cucumber strip and smiling at the garden table.',
     11:'Macro shot of one cucumber cut in half, juicy pale-green interior and clear droplets visible on the garden table; no people.',
     12:'Medium close shot of the same child eating a clean raw cucumber strip at the garden table.',
     13:'Close-up of a fresh cucumber and washed cucumber slices on the SAME table, no energy symbols or people.',
     14:'Close-up of cucumber ALREADY cut into long strips by an offscreen adult on the garden table; knife far away, no people.',
     15:'Close-up of neat green cucumber strips on a plate at the SAME table. No people.',
     16:'Close-up of a salad bowl of washed cucumber slices and other vegetables at the SAME table. No people.',
     17:'Medium close shot of the same child enjoying a washed cucumber strip beside the salad bowl.'},
 64:{5:'Close-up of one red and one ripe yellow tomato side by side on the tomato-garden table. No people.',
     7:'Medium shot of the same child at RIGHT gently picking a ripe red tomato from its garden vine.',
     8:'Medium close shot of the same child tasting a washed tomato wedge at the garden table; no unwashed fruit.',
     9:'Close-up of the same child smiling after tasting a washed red tomato wedge, sweet-sour expression.',
     10:'Medium close shot of the same child enjoying another washed tomato wedge at the SAME garden table.',
     11:'Medium shot of the same child holding one ripe tomato to show its round shape.',
     12:'Close-up of fresh tomato wedges, a bowl of ketchup and a plate of tomato-and-egg stir-fry on the SAME table; no icons, people or text.',
     13:'Close-up of finished red tomato ketchup in a small bowl beside ripe tomatoes at the SAME table; no hot stove or people.',
     14:'Close-up of a bowl of tomato ketchup beside tomatoes at the SAME table. No people.',
     15:'Medium close shot of the same child dipping one French fry into a small bowl of ketchup at the SAME table.',
     16:'Close-up of a finished plate of tomato and egg stir-fry on the SAME table, golden egg and red tomato pieces visible; no stove or people.',
     17:'Medium close shot of the same child tasting cooked tomato-and-egg stir-fry at the SAME table.'},
 65:{1:'Wide view of potato plants above a patch of soil in the same field; the edible tubers are underground, not hanging on branches. No people.',
     2:'Close-up of one clean brown potato on a field-side wooden table, potato plants in background. No people.',
     4:'Close-up of three potatoes on the table, one brown, one yellow-skinned and one purple-skinned. No people.',
     5:'Simple soil cross-section showing tan potato tubers attached to roots UNDERGROUND beneath green potato leaves. No people or text.',
     6:'Medium shot of the same child wearing garden gloves, gently digging beside a potato plant with a small trowel; tubers visible UNDERGROUND.',
     7:'Medium shot of the same child placing harvested potatoes into a basket on the field-side table, wearing garden gloves.',
     8:'Close-up of fully boiled potatoes in a bowl on the SAME field-side table; no hot pot or people.',
     9:'Close-up of finished baked potatoes on the SAME table, no oven or people.',
     10:'Close-up of a finished bowl of soft mashed potato on the SAME table. No people.',
     11:'Close-up of four finished potato dishes on the SAME table: boiled potato, baked potato, mashed potato, fries. No people or icons.',
     12:'Close-up of raw potato strips already cut by an offscreen adult on the SAME table; no knives, hot oil, hands or people.',
     13:'Close-up of finished golden French fries on a plate at the SAME table. No people.',
     14:'Medium shot of the same child smiling at a small plate of cooked French fries at the field-side table; no other children.',
     15:'Medium close shot of the same child dipping one cooked French fry into ketchup at the SAME table.',
     16:'Close-up of a finished bowl of mashed potato on the SAME table. No people.',
     17:'Medium shot of the same child smiling beside a basket of freshly harvested potatoes in the field; no globe or cartoon icons.'},
 66:{6:'Medium shot of the same child at RIGHT gently picking a ripe avocado from a low branch in the same orchard.',
     7:'Close-up of an avocado already cut in half by an offscreen adult on the orchard-side table; knife far away, hard pit visible; no people.',
     8:'Macro shot of soft pale-green avocado flesh inside a half fruit on the SAME table; large brown pit stays in the other half; no people.',
     9:'Medium close shot of the same child tasting a spoonful of soft avocado flesh from a PITLESS half at the orchard-side table; hard pit separate and far away.',
     10:'Close-up of the same child smiling after tasting creamy avocado, pitted avocado slices on the SAME table.',
     11:'Medium shot of the same child holding one whole avocado to show its pear-like shape, not eating the pit.',
     12:'Close-up of pitted avocado slices, a sandwich and a salad bowl on the SAME table; no people or icons.',
     13:'Close-up of pitted avocado slices inside a finished sandwich on the SAME table. No people.',
     14:'Close-up of pitted avocado cubes mixed with vegetables in a salad bowl on the SAME table. No people.',
     15:'Close-up of a finished avocado salad on the SAME table. A halved avocado with its hard pit may rest separately BESIDE the salad bowl; the salad itself contains only pitted avocado cubes. No people.',
     16:'Close-up of ripe avocado halves and salad on the SAME table; no medical icons, energy effects or people.',
     17:'Medium close shot of the same child eating a spoonful of pitted avocado salad at the SAME table.'},
 67:{7:'Medium shot of the same child wearing garden gloves, gently picking a purple eggplant from its low plant in the SAME garden.',
     8:'Close-up of one glossy purple eggplant beside a simple illustrated picture book showing an eggplant, on the garden-side table; no words, faces or people.',
     9:'Close-up of an eggplant already cut into chunks by an offscreen adult on the garden-side table; knife safely away, no people.',
     10:'Close-up of finished cooked eggplant pieces in a bowl on the SAME table; no hot pan or people.',
     11:'Close-up of roasted eggplant slices on a baking tray on the SAME table; no hot oven, hands or people.',
     12:'Close-up of a finished plate of roasted eggplant on the SAME table, dark purple skin and golden flesh visible. No people.',
     13:'Close-up of fresh purple eggplant beside cooked eggplant on the SAME table; no nutrition labels or people.',
     14:'Close-up of a balanced plate including roasted eggplant and other vegetables on the SAME table; no medical symbols or people.',
     15:'Medium close shot of the same child giving a thumbs-up beside a plate of cooked eggplant on the SAME table.',
     16:'Close-up of an open picture book with a simple realistic watercolor illustration of a purple eggplant, no face or text; no people.',
     17:'Medium close shot of the same child enjoying a small piece of cooked roasted eggplant at the SAME table.'},
 68:{5:'Close-up of freshly picked spinach on the garden-side table beside a prepared family-sized bowl of cooked spinach; no people.',
     6:'Wide view of a small produce stand at the edge of the SAME spinach garden, bundles of fresh spinach arranged neatly; no people.',
     7:'Medium shot of the same child holding a bunch of spinach at the garden-side produce stand; no other people visible.',
     8:'Close-up of spinach leaves being washed under clean water at the garden-side wash station; no hands or people.',
     9:'Close-up of a finished bowl of spinach and egg soup on the SAME garden-side table; no hot stove or people.',
     10:'Close-up of washed spinach leaves in a mixed salad bowl on the SAME table. No people.',
     11:'Medium close shot of the same child smiling with a spoonful of cooled spinach and egg soup at the SAME table.',
     12:'Close-up of spinach soup, a spinach salad and cooked spinach side by side on the SAME table; no people or icons.',
     13:'Close-up of dark-green spinach leaves and a prepared spinach meal on the SAME table; no glowing muscles or health symbols, no people.',
     14:'Medium shot of the same child smiling beside a plate of spinach at the SAME table, natural proportions, no oversized muscles.',
     15:'Medium shot of the same child giving a thumbs-up beside washed spinach at the SAME table.',
     16:'Medium shot of the same child pointing to fresh spinach at the garden-side produce stand; parents remain offscreen, no other people visible.',
     17:'Medium close shot of the same child eating a cooled spoonful of spinach and egg soup at the SAME table.'},
 69:{6:'Medium shot of the same child gently harvesting one corn ear from a stalk in the SAME corn field, no tools or other people.',
     7:'Close-up of a fully cooked corn on the cob resting in a bowl on the field-side table, steam fading; no hot pot or people.',
     8:'Medium close shot of the same child eating a cooled cooked corn on the cob at the SAME table.',
     9:'Close-up of cooked corn on the cob, corn kernels and a bowl of popcorn on the SAME table; no people or icons.',
     10:'Macro shot of bright yellow sweet-corn kernels removed from a cooked cob in a bowl on the SAME table. No people.',
     11:'Macro shot of a separate bowl of small HARD DRY POPCORN KERNELS, distinct from fresh sweet corn, on the SAME table. No people.',
     12:'Close-up of fluffy popped popcorn in a covered pot beside a few unpopped DRY POPCORN KERNELS on the SAME table; no stove, hot oil or people.',
     13:'Close-up of a bowl of finished fluffy popcorn on the SAME table. No people.',
     14:'Medium shot of the same child watching an outdoor movie screen in the field at dusk with a small bowl of popcorn, no other people.',
     15:'Close-up of cooked corn on the cob and fresh corn beside it on the SAME table; no health icons or people.',
     16:'Close-up of several corn foods on the SAME table: cooked cob, kernels and popcorn, no people or magical glow.',
     17:'Medium close shot of the same child eating a cooled cooked corn cob at the field-side table.'},
 70:{1:'Wide view of sprawling sweet potato VINES above the soil in the SAME field, edible roots underground. No people.',
     2:'Close-up of one RAW reddish-brown sweet potato on the field-side table, vines in background. No people.',
     3:'Close-up of one large and one small raw sweet potato side by side on the SAME table. No people.',
     4:'Macro shot of the earthy reddish-brown skin of a raw sweet potato on the SAME table. No people.',
     5:'Simple soil cross-section showing sweet potato STORAGE ROOTS attached below sprawling green vines, underground; no other vegetables, people or text.',
     6:'Wide soil cross-section of several sweet potato storage roots growing UNDERGROUND beneath green vines. No people.',
     7:'Medium shot of the same child wearing garden gloves, gently digging a sweet potato from the soil with a small trowel; no other people.',
     8:'Close-up of a finished roasted sweet potato on the field-side table with oven in distant background; no hot appliance, hands or people.',
     9:'Close-up of a roasted sweet potato split open on the SAME table, soft golden flesh and gentle steam visible; no people.',
     10:'Medium close shot of the same child tasting one COOLED roasted sweet potato piece at the SAME table.',
     11:'Close-up of three cooked sweet potato halves showing YELLOW, WHITE and PURPLE flesh side by side on the SAME table; no people.',
     12:'Macro shot of cooked yellow, white and purple sweet potato cross-sections on the SAME table. No people.',
     13:'Close-up of roasted sweet potato, boiled pieces and sweet potato porridge on the SAME table; no people or icons.',
     14:'Close-up of boiled sweet potato pieces beside a bowl of finished sweet potato porridge on the SAME table; no hot pot or people.',
     15:'Close-up of a finished bowl of golden sweet potato porridge on the SAME table. No people.',
     16:'Close-up of cooked sweet potato pieces on the SAME table, natural food image, no health symbols or people.',
     17:'Medium close shot of the same child enjoying a COOLED roasted sweet potato piece at the SAME table.'},
}

sections=list(re.finditer(r'### S(\d\d) ([^\n]+)(.*?)(?=\n---|\Z)',source,re.S))
assert len(sections)==18, len(sections)
raw=[]
for m in sections:
    i=int(m.group(1)); title=m.group(2).split('(')[0].strip(); body=m.group(3)
    def field(pat):
        x=re.search(pat,body)
        return x.group(1).strip() if x else ''
    mid=field(r'中间：([^\n]+)')
    setting=field(r'\*\*场景\*\*：([^\n]+)')
    camera=field(r'\*\*运镜\*\*：([^\n]+)')
    subtitle=field(r'\*\*字幕\*\*：([^\n]+)')
    if subtitle.startswith('无') or not subtitle:
        en=cn=None
    else:
        x=re.search(r'[\u4e00-\u9fff]',subtitle)
        en=subtitle[:x.start()].strip() if x else subtitle
        cn=subtitle[x.start():].strip() if x else ''
    if i in captions.get(num,{}): en,cn=captions[num][i]
    # Scene is a static first frame. Original middle-action stays as motion only.
    if i in scenes.get(num,{}):
        scene=scenes[num][i]
    else:
        lens=('Macro shot' if '大特写' in camera else 'Close-up' if '特写' in camera or '近景' in camera else 'Wide shot' if '远景' in camera or '全景' in camera else 'Medium shot')
        base=f'{lens} in the SAME {place}, near the same outdoor wooden table when fruit is prepared. {setting}。画面主体：{mid}。'
        if i in child_shots[num]:
            scene=base+' Only the same child from reference is visible, on the RIGHT and facing LEFT; no other people or animals.'
        else:
            scene=base+' No people, hands, faces or animals visible.'
        if i==18: scene='Wide golden-hour shot in the SAME '+place+', the same child at RIGHT facing LEFT, fruit plants at LEFT. No other people or animals.'
    motion=('镜头轻推，主体保持同一姿态与位置，最后停在清晰可辨的画面。' if i in scenes.get(num,{}) else mid+'。动作保持简单，最后停在清晰可辨的姿态。')
    raw.append(dict(id=f'shot{i:02d}',label=title,sub_en=en,sub_cn=cn,scene=scene,motion=motion,guard=i in child_shots[num]))

# Distribute 57 seconds over the eighteen beats, giving longer lines more time.
dur=[3]*18
for j,s in enumerate(raw):
    words=len((s['sub_en'] or '').split())
    if not words: dur[j]=2
    elif words>=15: dur[j]=5
    elif words>=9: dur[j]=4
while sum(dur)<57:
    cand=sorted(range(18),key=lambda j:(len((raw[j]['sub_en'] or '').split()),-dur[j]),reverse=True)
    for j in cand:
        if dur[j]<5:dur[j]+=1;break
while sum(dur)>57:
    cand=sorted(range(18),key=lambda j:(len((raw[j]['sub_en'] or '').split()),dur[j]))
    for j in cand:
        if dur[j]>2:dur[j]-=1;break
for s,d in zip(raw,dur):s['duration']=d
assert sum(dur)==57

brief=dict(title=f'{cnfruit} / {fruit.title()}',target_duration=57.0,max_duration=60.0,
           screen_direction=f'{place} and growing plants on LEFT; outdoor preparation table on RIGHT; child stays RIGHT and faces LEFT.',
           style=style,character=character,shots=raw)
(root/'brief.json').write_text(json.dumps(brief,ensure_ascii=False,indent=2)+'\n')
lines=[f'# page{num:03d} · 分镜脚本 v2','',f'主题：{cnfruit} / {fruit}。18 镜，57 秒。',
       '','## G1 修订','',
       '海报知识点与原剧本逐镜核对；事实与安全性问题见 `g1_review.md`。固定系列角色和户外制作桌，避免人物突然出现、场景跳跃及儿童接触刀具或热源。',
       '','## 屏幕方向','',brief['screen_direction'],'',
       '## 逐镜四要素','',
       '| 镜头 | 时间码 | 时长 | 主体与首帧/镜头 | 动作（起→止） | 衔接 | 双语字幕 |',
       '|---|---|---:|---|---|---|---|']
t=0
for i,s in enumerate(raw,1):
    start=t;t+=s['duration']
    stamp=lambda v:f'{v//60:02d}:{v%60:02d}'
    lines.append(f"| S{i:02d} | {stamp(start)}–{stamp(t)} | {s['duration']}s | {s['scene']} | {s['motion']} | "+('开场' if i==1 else f'承接 S{i-1:02d} 同一场地/物件')+f" | {s['sub_en'] or '无'} / {s['sub_cn'] or '无'} |")
(root/'script_v2.md').write_text('\n'.join(lines)+'\n')
notes={
 61:'补入海报“榴莲是一种特别的水果”；高树采摘、尖刺与开壳由画面外成人处理，儿童只接触已准备好的果肉和披萨。用同一儿童呈现喜爱口感，以空镜说明有人不喜欢气味。',
 62:'保留冠部与茎的词汇；烹煮镜头改为成品，沙拉使用已煮熟且放凉的西兰花，儿童远离热锅。健康表述改为营养描述。',
 63:'黄瓜清洗和品尝拆成相邻镜头；生吃的黄瓜均先洗净，切条由画面外成人完成；补入海报的“有趣蔬菜”知识点。',
 64:'保留红/黄成熟番茄、果实属性与番茄酱知识点；生吃前清洗，炒蛋与番茄酱只展示成品，避免儿童接触热锅。',
 65:'把“煮、烤、捣泥、薯条/薯片”的长句拆成对应镜头；热油与刀具不出现在儿童身边；结尾改问土豆生长位置。',
 66:'牛油果硬核单独留在桌上，儿童只吃去核果肉；切开由画面外成人完成；健康表述改为营养描述。',
 67:'明确 aubergine 为英式英语用词；切配与烹饪由画面外成人完成，故事书里展示写实茄子而非拟人角色；健康表述更审慎。',
 68:'补入海报的“菠菜鸡蛋汤”句；菜园边集市摊位维持空间连续，家长在画面外；肌肉变强的夸张健康描述改为营养表述。',
 69:'明确爆米花需专用品种的干燥玉米粒，区分鲜甜玉米粒与爆米花玉米粒；加热由画面外成人处理；健康表述更审慎。',
 70:'补入海报“这是一个烤地瓜”；地下根部与地上藤蔓的关系明确；儿童只吃已放凉的熟地瓜，健康表述改为营养描述。'}
(root/'g1_review.md').write_text(f'# page{num:03d} · G1 审查\n\n{notes[num]}\n\n18 镜 / 57 秒；`script_v2.md` 与 `brief.json` 已生成。\n')
print(root.name,len(raw),sum(dur),notes[num])
