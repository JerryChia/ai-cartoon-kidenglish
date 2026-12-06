import json
from pathlib import Path

ROOT = Path(__file__).parent
style = ('Hand-painted 2D storybook animation with soft watercolor textures, gentle pencil outlines, warm summer sunlight, lush watermelon leaves, natural child-friendly colors. Cinematic 16:9 frame. No text, no subtitles, no watermark.')
character = ('One cheerful young child, about six years old, short dark brown bob haircut, round brown eyes, light yellow short-sleeve shirt, blue denim overalls, red canvas shoes; consistent face, clothing and proportions in every shot. Only the child is the recurring character. The watermelon is a realistic striped fruit, not an anthropomorphic character.')

# id, seconds, label, English, Chinese, first-frame scene, motion, character visible
rows = [
 (4,'瓜田开场 / 远景','Today, let me tell you something about the watermelon.','今天让我来给你们讲讲西瓜。','Wide shot of a sunny watermelon field. One striped round watermelon sits on its vine at center, partially under broad green leaves. No people or animals in frame.','Slow push toward the central watermelon; leaves sway lightly.',False),
 (3,'完整西瓜 / 中近景','This is a watermelon.','这是一个西瓜。','Medium close shot of the same whole round watermelon at center, attached to its vine in the field. No people or animals in frame.','Camera gently moves closer while the vine and leaves sway.',False),
 (3,'绿色条纹 / 大特写','It has dark green and light green stripes.','它有深绿色和浅绿色的条纹。','Macro shot of the same watermelon rind filling the frame, alternating dark green and light green stripes. No people or animals in frame.','Very gentle camera pan across the stripes.',False),
 (3,'形状 / 中景','The watermelon is round or oval.','西瓜是圆形或椭圆形的。','Medium shot of the entire same watermelon on its vine, its round slightly oval silhouette clearly visible, bright field behind. No people or animals in frame.','Camera eases backward to reveal its full silhouette.',False),
 (3,'藤蔓 / 近景','It grows on the watermelon vine.','它长在西瓜藤上。','Close-up of the whole watermelon at left with its stem visibly connected to a winding green vine extending toward the right. No people or animals in frame.','Camera tracks from fruit along the connected vine.',False),
 (3,'采瓜置桌 / 中景',None,None,'Medium shot at field edge: the same child stands to the RIGHT of the striped watermelon, facing LEFT, hands gently ready to lift it. A wooden picnic table is behind the child on the RIGHT. No knife visible.','The child gently picks up the fruit and places it on the nearby table.',True),
 (3,'成人切瓜 / 桌面近景','Let me cut the watermelon into slices.','让我把西瓜切成片。','Close-up of the same watermelon on the wooden table, already halved; a kitchen knife rests safely on the far edge of the table, away from the child. No humans, hands, faces or animals in frame.','An adult outside the frame carefully cuts one slice; the shot avoids showing hands or the child near the knife.',False),
 (3,'一片西瓜 / 特写','This is a slice of watermelon.','这是一块西瓜。','Close-up of one triangular watermelon slice on the same wooden table, red flesh, green rind and black seeds clearly visible. No people or animals in frame.','Camera gently pushes toward the slice.',False),
 (3,'红色瓜瓤 / 大特写','Look, the red part is flesh.','看，红色的部分是瓜瓤。','Macro shot of the red flesh of that same slice filling the frame, fresh and moist, green rind only at bottom edge. No people or animals in frame.','Tiny glints of light play across the moist red flesh.',False),
 (2,'黑色西瓜籽 / 大特写','The black ones are seeds.','黑色的是籽。','Macro shot of several black seeds embedded in red watermelon flesh on the same slice. No people or animals in frame.','Camera moves subtly from one black seed to the next.',False),
 (2,'挑出瓜籽 / 近景','I take out the seeds.','我把籽挑出来。','Close-up of the same child’s hand at the wooden table, gently picking a black seed from the watermelon slice; child sleeve is light yellow, no face in frame.','Child removes one seed and puts it on a small plate.',True),
 (3,'咬一口 / 中近景',None,None,'Medium close shot of the same child in yellow shirt and blue overalls at the table, facing LEFT, holding the seed-free red watermelon slice near the mouth.','Child takes one bite and smiles.',True),
 (3,'多汁香甜 / 面部特写','Take a bite, it is juicy and sweet.','咬一口，多汁又香甜。','Close-up of the same smiling child facing LEFT, holding the bitten watermelon slice, a tiny glistening drop of juice on the fruit, neat and clean.','Child smiles with delight; a drop of juice glints on the slice.',True),
 (4,'黄瓤西瓜 / 特写','Some watermelon flesh is yellow.','有些西瓜瓤是黄色的。','Close-up of a second watermelon slice with bright yellow flesh on the RIGHT side of the same wooden table; the red slice remains at the LEFT edge. No people or animals in frame.','Camera slides right to reveal the yellow slice.',False),
 (2,'红黄对比 / 俯拍','Look, there is one over there.','看，那里就有一块。','Top-down shot of the red-fleshed slice on the LEFT and yellow-fleshed slice on the RIGHT side by side on the wooden table. No people or animals in frame.','Camera settles to show both colors clearly.',False),
 (3,'准备果汁 / 中近景',None,None,'Medium close shot on the same outdoor table: one adult hand holds pieces of RED watermelon flesh above a clear blender jar. Yellow slice stays on a small plate to the RIGHT. No child or animals in frame.','Adult hand drops red fruit pieces into the blender; simple cut to filled jar.',False),
 (3,'一杯西瓜汁 / 特写','This is a cup of watermelon juice.','这是一杯西瓜汁。','Close-up of a clear glass filled with red watermelon juice and a paper straw on the same wooden table. Red and yellow slices sit behind it. No people or animals in frame.','The juice surface gently settles; camera slowly pushes closer.',False),
 (3,'快乐品尝 / 中近景',None,None,'Medium close shot of the same child in yellow shirt and blue overalls at the outdoor table, facing LEFT, holding the glass of red watermelon juice with both hands, straw near lips.','Child takes one sip and smiles, eyes narrowing with joy.',True),
 (4,'夕阳提问 / 远景','What colors can watermelon flesh be?','西瓜的瓜瓤可以是什么颜色的？','Wide golden-hour shot of the watermelon field and the same wooden table. The same child stands at the RIGHT of frame, facing LEFT toward the field, red and yellow slices visible on the table.','Camera slowly pulls back as the light warms toward sunset.',True),
]

shots = []
elapsed = 0
lines = ['# page048 · 分镜脚本 v2', '', '## 一、相对原稿的修订', '', '- 补入海报遗漏的 “This is a slice of watermelon.”；改为 19 镜、总长 57 秒。', '- 将 “We never eat seeds.” 改为 “I take out the seeds.”，避免错误的绝对化知识点。', '- 固定同一位小朋友从采瓜到喝果汁；刀具只由画面外成人操作。', '- 榨汁和品尝都在瓜田旁同一张木桌进行；结尾以夕阳暖光交代时间流逝。', '- 结尾改问 “What colors can watermelon flesh be?”，对应红瓤与黄瓤两种答案。', '', '## 二、屏幕方向锁定', '', '瓜田在画面左侧，木桌在右侧；小朋友始终位于桌子右侧并朝左看。红瓤切片在桌面左侧，黄瓤切片在右侧。', '', '## 三、逐镜四要素与时间码', '', '| 镜头 | 时间码 | 主体与首帧 | 动作（起→止） | 镜头 | 衔接 | 台词 |', '|---|---|---|---|---|---|---|']
for i, (dur,label,en,cn,scene,motion,guard) in enumerate(rows,1):
    sid=f'shot{i:02d}'
    shots.append(dict(id=sid,duration=dur,label=label,sub_en=en,sub_cn=cn,scene=scene,motion=motion,guard=guard))
    start=elapsed; elapsed+=dur
    def tc(s): return f'{s//60:02d}:{s%60:02d}'
    link='开场' if i==1 else f'接 S{i-1:02d} 同一瓜田/木桌与物件位置'
    lines.append(f'| S{i:02d} | {tc(start)}–{tc(elapsed)} | {scene} | {motion} | {label} | {link} | {en or "无"} / {cn or "无"} |')
lines += ['', '## 四、知识点覆盖', '', '海报中的开场、西瓜、切片、果汁、形状、藤蔓、条纹、切片动作、红瓤、口感、黑籽、黄瓤均有对应镜头。原稿的绝对化籽句采用修正措辞。', '', '## 五、情绪与生成参数', '', '清新发现 → 观察外形 → 期待切开 → 认识瓜瓤与籽 → 享用 → 发现黄瓤 → 果汁与夕阳提问。19 镜，57 秒，16:9 手绘绘本风格；逐镜首帧图不含字幕。']
assert elapsed == 57, elapsed
brief=dict(title='西瓜 / Watermelon',target_duration=57.0,max_duration=60.0,screen_direction='Field LEFT, outdoor wooden table RIGHT; child stays to the RIGHT of the table and faces LEFT. Red flesh slice LEFT, yellow flesh slice RIGHT.',style=style,character=character,shots=shots)
(ROOT/'brief.json').write_text(json.dumps(brief,ensure_ascii=False,indent=2)+'\n')
(ROOT/'script_v2.md').write_text('\n'.join(lines)+'\n')
print(f'Wrote {len(shots)} shots, {elapsed} seconds')
