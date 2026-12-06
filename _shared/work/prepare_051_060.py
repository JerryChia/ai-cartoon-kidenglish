"""Prepare one requested fruit page at a time from its poster-backed draft."""
import json
import re
import sys
from pathlib import Path

P = Path(__file__).parent
num = int(sys.argv[1])
assert 51 <= num <= 60
root = P / f'page{num:03d}'
source = (root / 'script.md').read_text()
style = ('Hand-painted 2D watercolor storybook animation, gentle pencil outlines, warm natural sunlight, natural child-friendly colors, cinematic 16:9 frame. No text, no subtitles, no watermark.')
character = ('Exactly one recurring child from the reference image: about six years old, short dark brown bob haircut, round brown eyes, light yellow short-sleeve shirt, blue denim overalls, red canvas shoes. Consistent face, clothing and proportions. Fruit is realistic and never anthropomorphic.')
names = {51:('grape','葡萄','vineyard'),52:('lemon','柠檬','lemon orchard'),53:('apple','苹果','apple orchard'),54:('blueberry','蓝莓','blueberry garden'),55:('pineapple','菠萝','pineapple field'),56:('kiwi fruit','猕猴桃','kiwi vine arbor'),57:('cherry','樱桃','cherry orchard'),58:('peach','桃子','peach orchard'),59:('orange','橙子','orange orchard'),60:('pear','梨','pear orchard')}
fruit,cnfruit,place=names[num]

# Scenes where the single recurring child should be visible. Other scenes are fruit or prop shots.
child_shots={
 51:{8,9,10,15,16,17,18}, 52:{5,7,10,11,12,16,18},
 53:{5,11,12,13,18},54:{6,9,10,11,12,17,18},
 55:{6,9,10,15,16,17,18},56:{6,11,12,14,17,18},
 57:{7,8,9,10,12,14,17,18},58:{10,14,15,18},
 59:{7,12,13,14,17,18},60:{7,10,11,12,13,16,17,18}}

# Corrections to the original draft. Poster wording is kept unless it is missing,
# factually wrong, or would give children an unsafe instruction.
captions={
 51:{2:('This is a cluster of grapes.','这是一串葡萄。'),12:('This is a single grape. Grapes are these lovely little fruits.','这是一颗葡萄。葡萄是可爱的小水果。')},
 52:{6:('Lemons are a kind of fruit.','柠檬是一种水果。'),12:(None,None),16:('It tastes sour and sweet.','柠檬水尝起来酸酸甜甜。'),17:('These are lemon seeds.','这些是柠檬籽。')},
 53:{5:('Apples are very lovely fruits.','苹果是非常可爱的水果。'),7:('You can peel the skin off with a peeler.','你可以用削皮器削掉果皮。')},
 54:{12:('Blueberries contain nutrients that help keep us healthy.','蓝莓含有帮助我们保持健康的营养。'),18:('What color are blueberries?','蓝莓是什么颜色的？')},
 55:{4:('The green part is called the crown.','绿色的部分叫冠部。'),15:('Pineapple contains useful nutrients.','菠萝含有有益的营养。'),17:('We can share pineapple with friends.','我们可以和朋友分享菠萝。')},
 56:{14:('Kiwi fruits have nutrients that help our bodies stay healthy.','猕猴桃含有帮助身体保持健康的营养。')},
 57:{11:('Cherries have pits.','樱桃有果核。'),12:('Remember to take out the cherry pit.','记得把樱桃核取出来。'),13:('Cherries contain vitamins and other nutrients.','樱桃含有维生素和其他营养。'),18:('Should we take out the cherry pits?','我们应该把樱桃核取出来吗？')},
  58:{5:('Peaches can be red, pink, and yellow.','桃子可以是红色、粉色和黄色的。')},
 59:{9:('When you open an orange, you can see many pieces inside.','剥开橙子，可以看到里面有许多瓣。'),10:('We call them orange segments.','我们叫它们橙子瓣。')},
 60:{8:('Wash a pear before eating.','吃梨前先洗干净。'),9:('You can peel it if you like.','喜欢的话可以削皮。')},
}

# Overrides anchor a visually safe and coherent first frame where the draft's
# action is overloaded, spatially discontinuous, or factually incorrect.
scenes={
 51:{2:'Close-up of one purple CLUSTER OF GRAPES hanging from a grape vine. No people or animals.',
     9:'Medium close shot of the same child seated at the vineyard table, facing LEFT, holding one HALVED grape between fingers near the mouth; a small bowl of halved grapes is on the table. No whole grapes near the mouth.',
     12:'Macro shot of ONE SINGLE purple grape resting on the outdoor wooden table, separate from its bunch. No people or animals.',
     13:'Medium close shot of purple grapes already in a clear blender jar on the SAME outdoor table under the vine arbor. No people, hands or animals.',
     15:'Medium close shot of the same child seated at the vineyard table, facing LEFT, holding a cup of purple grape juice with both hands and smiling in anticipation. No whole grape near the mouth.'},
 52:{8:'Close-up of a lemon already cut in half on the outdoor orchard table, juicy pulp visible. A knife rests safely at the far edge; no people, hands or animals.',
     13:'Close-up of lemon halves beside a clear glass of water and a spoon on the SAME orchard table. No people, hands or animals.',
     15:'Medium shot of several glasses of lemonade neatly arranged on the SAME orchard table. No people or animals.'},
 53:{6:'Close-up of a red apple under a gentle stream of clean water at the orchard-side wash station. No people or animals.',
     7:'Close-up of a washed apple with a neat curl of peel beside it on the outdoor orchard table. A peeler lies safely away; no people, hands or animals.',
     8:'Close-up of the same apple already cut into two halves on the outdoor table, knife safely resting far away. No people, hands or animals.',
     13:'Medium close shot of the same child at the apple orchard table holding a clean apple and smiling, no magical rays or medical symbols.',
     14:'Medium close shot of apple pieces already placed in an unbaked pie crust on the SAME outdoor table. No people or animals.',
     15:'Close-up of a finished golden apple pie on the SAME table. No people or animals.'},
 54:{7:'Macro shot of a blueberry cut in half on the garden table, thin dark-blue skin and pale greenish-white juicy flesh visible. No people or animals.',
     8:'Macro shot of the same halved blueberry with pale juicy flesh and dark blue skin, a tiny juice droplet on the garden table. No people or animals.',
     12:'Medium close shot of the same child happily examining a bowl of fresh blueberries; no eyes-as-stars, medical symbols or text.',
     13:'Close-up of blueberry muffin batter and a finished muffin side by side on the SAME outdoor table; no stove, hands or people.',
     14:'Close-up of finished golden blueberry muffins on the SAME outdoor table. No people or animals.',
     15:'Close-up of a plain cream cake beside fresh blueberries on the SAME outdoor table. No people or animals.'},
 55:{1:'Wide shot of a sunny PINEAPPLE FIELD. One ripe golden pineapple with a green leafy crown grows from the center of a low spiky plant at ground level. NO tree. No people or animals.',
     2:'Close-up of one ripe golden pineapple with green leafy crown growing from a LOW GROUND PLANT. NO tree. No people or animals.',
     5:'Wide shot of many pineapple plants growing LOW TO THE GROUND in straight rows, each plant holding one fruit above its leaves. NO pineapple trees. No people or animals.',
     6:'Medium shot of the same child wearing safe garden gloves at the RIGHT of one low pineapple plant, facing LEFT, looking at a ripe pineapple. NO tree.',
     8:'Close-up of pineapple already sliced by an offscreen adult on the outdoor field-side table; knife safely far away. No people, hands or animals.',
     9:'Medium close shot of the same child at the outdoor field-side table, facing LEFT, holding one peeled and cored pineapple chunk near the mouth; spiky skin is far away.',
     15:'Medium shot of the same child smiling beside a bowl of fresh pineapple pieces at the outdoor table; no medical icons or magical powers.',
     17:'Medium shot of the same child at RIGHT arranging separate plates of peeled pineapple chunks, pineapple cake and juice for sharing on the outdoor field-side table. No other people or animals.',
     18:'Wide golden-hour shot of a PINEAPPLE FIELD with many low ground plants and the same child at RIGHT. NO trees.'},
 56:{5:'Wide shot of kiwi fruits hanging from a climbing VINE ARBOR, not a tree. No people or animals.',
     7:'Close-up of a kiwi fruit partly peeled on the outdoor arbor-side table, thin brown fuzzy peel curled beside green flesh. No people, hands or animals.',
     13:'Close-up of green and golden kiwi halves side by side on the same table, showing small black seeds; no vitamin labels or text.',
     14:'Medium close shot of the same child smiling while holding a prepared slice of kiwi, with green and golden kiwi halves on the table. No medical symbols.',
     18:'Wide golden-hour shot of kiwi fruit hanging from the VINE ARBOR, the same child on the RIGHT. No kiwi tree.'},
  57:{8:'Medium close shot of the same child at the cherry orchard table, holding a PITTED cherry half near the mouth; pit already removed onto a small plate.',
     9:'Close-up of the same child smiling at the orchard table after tasting a PITTED cherry half; a plate of pitted halves is visible, no whole fruit near mouth.',
     10:'Medium close shot of the same child enjoying another PITTED cherry half at the orchard table; pit is on a separate plate, no whole fruit near mouth.',
     11:'Macro shot of one cherry cut in half with its single hard pit clearly visible on the outdoor table. No people or animals.',
     12:'Medium close shot of the same child pointing to a small cherry pit on a separate plate, with a pitted cherry half on another plate. No pit in mouth.',
     13:'Close-up of fresh cherries in a bowl on the outdoor table, no vitamin letters, labels or medical symbols.',
     14:'Medium close shot of the same child smiling beside a bowl of fresh cherries, no medical symbols.',
     15:'Close-up of cherry ice cream mixture and one finished scoop in a bowl on the SAME outdoor table, no machines or people.',
     16:'Close-up of pink cherry ice cream in a cone topped with small chopped PITTED cherry pieces, no whole cherry, on the SAME outdoor table. No people or animals.',
     17:'Medium close shot of the same child smiling with a cone of pink cherry ice cream topped with small chopped PITTED cherry pieces, no whole cherry.'},
  58:{7:'Wide shot of the SAME peach tree in SPRING bloom, soft pink blossoms and no ripe fruit, an unmistakable seasonal transition. No people or animals.',
     8:'Medium shot of a small green peach growing where a blossom has fallen on the same branch, spring-to-summer transition implied. No people or animals.',
     11:'Close-up of a peach already halved on the outdoor orchard table, knife safely far away. No people, hands or animals.',
     13:'Macro shot of one peach half showing the single hard pit in its center. No people or animals.',
     14:'Medium close shot of the same child at the outdoor orchard table holding a washed, PIT-FREE peach slice near the mouth; the hard pit remains separately on the table.',
     15:'Close-up of the same child smiling after eating a PIT-FREE peach slice at the SAME orchard table; no whole peach at mouth.',
     16:'Close-up of already cut, pit-free peach flesh in a clear blender jar and a glass on the SAME outdoor table; no people, hands or animals.',
     17:'Close-up of one glass of peach juice beside pit-free peach slices on the SAME outdoor orchard table. No people or animals.'},
  59:{8:'Close-up of an orange partly peeled on the outdoor orchard table, curl of thick orange peel beside it. No people or animals.',
     9:'Close-up of the same peeled orange opened into two halves on the outdoor table, orange segments visible. No people or animals.',
     10:'Macro shot of many distinct orange SEGMENTS arranged inside a peeled orange on the outdoor table. No people or animals.',
     15:'Medium close shot of peeled orange segments in a clear blender jar on the SAME orchard table. No people or animals.',
     16:'Close-up of one glass of fresh orange juice beside peeled orange segments on the SAME orchard table. No people or animals.',
     17:'Medium close shot of the same child sipping orange juice from a glass at the SAME orchard table. Only one child is visible.'},
  60:{8:'Close-up of a yellow-green pear under a gentle stream of clean water at the orchard-side wash station. No people or animals.',
     9:'Close-up of a clean pear on the SAME outdoor table with an optional curl of peel beside it; peeler safely away. No people or animals.',
     14:'Medium close shot of pear cubes in a clear blender jar on the SAME outdoor orchard table. No people or animals.',
     15:'Close-up of a glass of pale golden pear juice beside washed pear pieces on the SAME outdoor orchard table. No people or animals.',
     16:'Medium close shot of the same child drinking from the glass of pale golden pear juice at the SAME orchard table. Only one child is visible.',
     17:'Medium shot of the same child at RIGHT holding a washed pear toward an offscreen friend at LEFT in the SAME orchard; only the recurring child is visible.'},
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
    if num==58 and i==18:
        en='What hard thing is inside a peach?';cn='桃子里面硬硬的是什么？'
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
    motion=mid+'。动作保持简单，最后停在清晰可辨的姿态。'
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
           screen_direction=f'{place} and fruit plants on LEFT; outdoor preparation table on RIGHT; child stays RIGHT and faces LEFT.',
           style=style,character=character,shots=raw)
(root/'brief.json').write_text(json.dumps(brief,ensure_ascii=False,indent=2)+'\n')
lines=[f'# page{num:03d} · 分镜脚本 v2','',f'主题：{cnfruit} / {fruit}。18 镜，57 秒。',
       '','## G1 修订','',
       '海报知识点与原剧本逐镜核对；事实与安全性问题见 `g1_review.md`。固定系列角色和户外制作桌，避免人物突然出现、场景跳跃及儿童接触刀具或机器。',
       '','## 屏幕方向','',brief['screen_direction'],'',
       '## 逐镜四要素','',
       '| 镜头 | 时间码 | 时长 | 主体与首帧/镜头 | 动作（起→止） | 衔接 | 双语字幕 |',
       '|---|---|---:|---|---|---|---|']
t=0
for i,s in enumerate(raw,1):
    start=t;t+=s['duration']
    stamp=lambda v:f'{v//60:02d}:{v%60:02d}'
    lines.append(f"| S{i:02d} | {stamp(start)}–{stamp(t)} | {s['duration']}s | {s['scene']} | {s['motion']} | "+('开场' if i==1 else f'承接 S{i-1:02d} 同一果园/物件')+f" | {s['sub_en'] or '无'} / {s['sub_cn'] or '无'} |")
(root/'script_v2.md').write_text('\n'.join(lines)+'\n')
notes={
 51:'补入海报遗漏的“一串葡萄”和“一颗葡萄”两句；将制作果汁移到葡萄架旁桌子。儿童食用镜头展示切半葡萄，降低整颗葡萄噎住的风险。',
 52:'补入海报遗漏的“柠檬是一种水果”和柠檬籽知识点；“又酸又甜”调整到加水调味后的柠檬水镜头，原味柠檬仍明确为酸。刀具和制作饮品由画面外成人完成。',
 53:'补入海报遗漏的“苹果是非常可爱的水果”；苹果不必一定削皮，改成可选择削皮；清洗、切开与制作均在果园旁安全桌面完成。',
 54:'“蓝莓护眼”改为更审慎的营养表述；果肉按常见栽培蓝莓画为浅色，不沿用原稿“深紫色果肉”；松饼/蛋糕展示成品，不让短镜头承担完整烹饪过程。',
 55:'原稿称菠萝长在树上，已纠正为贴地的菠萝植株；强身治病式措辞改为营养和分享。',
 56:'猕猴桃长在藤架而非树上；“吃了会强壮”改为审慎的营养表述。',
 57:'樱桃内是硬果核，不是可咀嚼的小种子；儿童只品尝去核樱桃，果核单独展示。',
 58:'成熟桃子的颜色剔除绿色；春季开花与夏季结果分镜表达时间变化；硬桃核单独展示。',
 59:'保留瓣状果肉知识点；剥皮、分瓣、榨汁均在同一户外桌面。',
 60:'梨应先清洗，削皮是可选做法；保持果园和户外桌面的空间连续。'}
(root/'g1_review.md').write_text(f'# page{num:03d} · G1 审查\n\n{notes[num]}\n\n18 镜 / 57 秒；`script_v2.md` 与 `brief.json` 已生成。\n')
print(root.name,len(raw),sum(dur),notes[num])
