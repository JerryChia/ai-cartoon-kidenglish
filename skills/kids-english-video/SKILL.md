---
name: kids-english-video
description: 用 AI 流水线制作儿童英语启蒙动画短视频（剧本审查 → 角色三视图与表情图 → 分镜图 → 逐镜图生视频 → 双语字幕/配乐/配音 → 合成成片）。当用户要求"做一条儿童英语启蒙动画/英语教学短视频/绘本动画"、"把这个剧本做成动画"、"用 AI 生成儿童英语视频"、"复刻某条英语启蒙视频"时使用。内置剧本审查与分镜连贯性检测方法（节拍拆解 / 分镜四要素 / 视觉流与动作衔接）、角色一致性锁定、逐段生成与成片验收流程，以及各阶段的用户确认检查点。
---

# 儿童英语启蒙动画制作流水线

## 0. 铁律（先读）

1. **每一步都要用户确认后再往下走。** 完整确认点清单见 `references/checkpoints.md`，动手前先读一遍。
2. **剧本有矛盾就停下来**，不要自己替用户改。列成"矛盾 + 备选方案 + 推荐"，让用户决策。宁可多问一轮，也不要带着矛盾往下做——错误会在分镜和视频阶段被放大数倍。
3. **不许跳过"角色三视图 + 表情图"直接出分镜。** 角色一致性是全片的地基。
4. **不许一次性生成整片。** 按镜头逐段生成视频，再拼接。
5. **成片总时长先定死**（如 ≤60s），逐镜时长之和必须等于它。时长超了要回头砍节拍，不是硬压每镜。

## 0.1 两个根：入库件 vs 产物（2026-10-19 起）

一页的东西按「会不会进 git」物理分开，**同名同级**：

```
<分类>/work/pageNNN/   入库件：brief.json、script*.md、g1_review.md、pageNNN.png、
                    character/ref.png、storyboard/qa.json
<分类>/work/characters/  多页共用的角色锚点实体；页内 character/ref.png 是指向它的相对软链（README §5.1）
<分类>/tmp/pageNNN/    产物：storyboard/（图+sheet）、character/{turnaround,expressions}.png、
                    clips/、parts/、subs/、voice/、music/、review/、final/
<分类>/index.html      看板（make_progress.py 生成，不入库）
```

* 脚本一律 `--root <分类>/work`，产物根 `--tmp`（缺省 `<root>/../tmp`）。
  **唯一权威定义在 `scripts/_paths.py`**，别在别处再写一套推断。
* 生成类脚本收显式 `--out`/`--project`，调用方直接把产物路径指到 `tmp/`（完整命令表见
  `kid-english/README.md` §5）。
* 看板同时引用两个根，**要按分类目录打开**（静态服务根 = `<分类>/`），不能写 `../`（见 `pitfalls.md` #24）。
* 产物不再入 git：分机交接改走共享盘（`references/split-g4-g5.md`），
  `sync_artifacts.sh push` 已停用，只剩 `status` / `pull`。
* **角色锚点**：多页共用同一角色时实体在 `<分类>/work/characters/<id>.png`，页内 `character/ref.png`
  是相对软链；建链/回滚/体检用 `scripts/anchor.py`（`link` / `unlink` / `check`），只读盘点用
  `scripts/anchor_audit.py`。改锚点改 `characters/` 那份，**别改页内那份**（会把软链替换成实体、那页脱组，见 `pitfalls.md` #35）。

## 1. 阶段总览

阶段按**快慢**归成 5 个可独立执行的分组（G1–G5），分组规则与跨会话接力协议见
`references/staged-generation.md`（**批量作业或多会话作业前必读**）。

| 组 | 阶段 | 产物 | 用户确认 | 主要脚本 |
|:--:|:---|:---|:--:|:---|
| **G1** | 1 剧本审查 | 审查报告（事实/逻辑/可执行性） | ✅ | — |
| **G1** | 2 连贯性检测 | 节拍表 + 四要素表 + 矛盾清单 + `brief.json` | ✅ | — |
| **G2** | 3 角色定妆 | 三视图 + 九宫格表情图 + 单角色参考图 | ✅ | `gen_character.py` |
| **G3** | 4 分镜图 | N 张分镜图 + 分镜板 | ✅ | `gen_storyboard.py` `make_sheet.py` `qa_storyboard.py` |
| **G4** | 5 视频片段 | N 段 mp4 | ⚠️抽查 | `gen_clips.py` `review_clips.py` `run_stage.sh`（可放服务器跑，见 §5.1） |
| **G5** | 6 字幕/配乐/配音 | 字幕 PNG / BGM / 人声 wav | ✅配音方案 | `make_subs.py` `make_music.py` + `<repo>/kid-english/_env/tts/scripts/` |
| **G5** | 7 合成验收 | 成片 mp4（烧录字幕）+ mkv（内封软字幕） | ✅ | `build_video.py` |
| **G5** | 8 配音归档 | `tts/` 资产 + 对比页 | — | `apply_voice.sh` `make_demo.py` |

### 1.1 分步生成规则（摘要）

1. **产物即契约**：G(n+1) 只读 G(n) 的产物文件（`work/pageNNN/brief.json` / `work/pageNNN/character/ref.png` /
   `tmp/pageNNN/storyboard/*.png` / `tmp/pageNNN/clips/*.mp4`），不依赖上一轮的会话上下文。
   所以 **G4 可以交给另一个会话、甚至另一台机器单独跑**。
2. **幂等 + 可续跑**：所有生成脚本跳过已存在的产物，`--force` 才重做。中断后重跑同一条命令，
   **不要删目录重来**；补单镜用 `--only shot07,shot12`。
3. **快慢分层**：G1–G3 分钟级（G2+G3 每页实测约 8 分钟）、G4 小时级（每页 15–70 分钟，
   比 G2+G3 贵 5–15 倍）。**不要把 G4 与 G1–G3 塞进同一轮**。
   批量作业顺序固定为：先把所有项目的 G1–G3 跑完 → 复核分镜板 → 再统一跑 G4。
   **总工期由 G4 决定，不是 G3**——G3 是网络等待型、可多机并行，G4 并行会排队。
   排产前读 `references/throughput.md`（各阶段实测耗时、`--jobs` 甜点、瓶颈排序），别凭印象估。
4. **批量执行用 `run_stage.sh`**，不要手搓循环：
   ```bash
   scripts/run_stage.sh --stage g4  --range 011 030 --jobs 3    # 只跑视频片段
   scripts/run_stage.sh --stage g5  --range 011 030             # 只跑字幕/配音/配乐/合成
   scripts/run_stage.sh --stage all --range 003 010 --jobs 3    # 单机全流程
   ```
   它自带前置条件把关（分镜不齐不跑 G4、片段不齐不跑 G5）、逐页失败隔离、时长护栏与日志归档。
   **G4 可以放到常开的服务器上跑，G5 留在本机**（G4 是纯网络 I/O，不需要 GPU；G5 要本机 TTS 与字体），
   两台机器之间**走共享盘**交接产物（产物不入 git）：见 `references/split-g4-g5.md`。
5. **进度用 `status.py` 判定**，不要凭记忆：
   ```bash
   python3 scripts/status.py --root <分类>/work        # 表格；加 --json 供脚本消费
   ```
   要给用户看整批进度就渲染成看板（左侧项目列表 + 右侧 G1–G5 详情）：
   ```bash
   python3 scripts/make_progress.py --root <分类>/work   # 写 <分类>/index.html
   ```
   看板放在**分类目录根** `<分类>/index.html`，引用的路径都带根前缀（`work/page003/page003.png`、
   `tmp/page003/final/movie.mp4`），不拷图片、视频也能直接播；**不要用 `../` 上级路径**
   （服务只暴露所给目录，见 `pitfalls.md` #24），所以打开时把**分类目录**交给静态服务。
   它是静态页，每跑完一个阶段重跑一次这条命令即可刷新。
6. **并发只开 2–3 路**（`gen_storyboard.py --jobs 3` / `gen_clips.py --group i/3`）。
   实测：G3 生图 `--jobs 3` 是甜点，`--jobs 6` 只多 19% 吞吐、单张延迟却翻倍（31 s → 89 s）；
   G4 开 3 路以上每段反而更慢。网关会排队，**要更快只能加机器，不是加并发**。
   数字与重测方法见 `references/throughput.md`（`scripts/bench_gateway.py`）。
7. **批量模式下检查点合并**：C0 一次问清全批共用参数；C1–C5 不停、结果写进各项目文档后集中复核；
   **C6（分镜板）不可省**；C7/C8 属于 G5。详见 `references/staged-generation.md` 第 5 节。
   **分机执行时 `review/all_clips.png` 是唯一不可省的检查点**（片段错了，G5 全部白做）。

## 2. 阶段 1–2：剧本审查与连贯性检测

**这是整个流程里最省时间的投资。** 详细方法见 `references/script-review.md`，要点：

- **剧情节拍拆解**：一句话一个节拍，节拍数 = 镜头数。日常铺垫可快速带过，关键冲突/情绪反转/悬念结尾单独规划镜头。统计"缺过渡"的位置（空间跳跃、时间跳跃）。
- **分镜四要素检测**：每镜必须有 **主体 / 动作 / 镜头 / 衔接** 四要素。最常缺的是**衔接**——"上一镜末帧姿态必须成为本镜首帧姿态"。
- **动作过载检测**：单镜塞 4 个以上连续动作必然糊成 PPT。经验阈值：**一镜不超过 2–3 个连续动作**，3s 以上镜头要重点检查。
- **视觉流检测**：先锁死**屏幕方向**（如"室内窗外恒在左、花园家在右"），全片不可随意翻转；唯一允许的反向必须用"转头/转身"动作明确交代。
- **动势见机**：在动作即将发生的瞬间截断，把"预备姿态"作为下一镜起始帧。

产出：修订版剧本（含逐镜时间码、四要素表、屏幕方向锁定说明）+ 矛盾清单。

**遇到矛盾时**，按 `references/checkpoints.md` 的格式向用户提问（矛盾描述 / 2–3 个改法 / 代价 / 推荐）。

## 3. 阶段 3：角色三视图 + 表情图

```bash
# <W> = <分类>/work/pageNNN（入库件）  <T> = <分类>/tmp/pageNNN（产物）
python3 scripts/gen_character.py --brief <W>/brief.json --out <T>/character --ref-out <W>/character/ref.png
```

- 先出**三视图**（正面/四分之三/侧面/背面，同比例同姿势）作为角色基准图
- 再用三视图作参考图出**九宫格表情图**
- 展示给用户确认：外观、比例、配色、风格
- 同一页角色要变形（生命周期 / 换装）时，**每形态补一张锚点** `ref-<形态>.png`：
  `gen_character.py --ref-out <W>/character/ref-tadpole.png --ref-only --character-text "<形态描述>"`，
  并在 brief 顶层 `stages` 里按形态给「描述 + 锚点」、单镜用 `"stage": "<形态名>"` 选用
  （细节见 `references/staged-generation.md` §3 G2/G3）

**关键坑**：三视图里有 4 只猫 → 后续分镜会**复制出多只猫**。确认角色后，**另生成一张"单角色参考图"**（一只、全身、平背景），后续所有分镜统一用它作参考图。见 `references/pitfalls.md`。

**主角之外还有一个"反复出现的固定物件"（工程车 / 船 / 自行车…）时**：同一阶段再出一张
**物件定妆图** `<W>/pageNNN/vehicle/ref.png`（单张 3/4、**带街景底**、无文字），
在 brief 里声明 `refs`（见 §8）。只靠 `scene` 文字描述锁不住车 —— 实测同一页 18 镜里车会各长一副样子，
而"把车挂到生视频阶段"会把构图带偏。完整做法、判分与全批顺序见 **`references/vehicle-pages.md`**。

风格 prompt 模板见 `references/prompts.md`。

## 4. 阶段 4：分镜图

```bash
python3 scripts/gen_storyboard.py --brief <W>/brief.json --out <T>/storyboard --ref <W>/character/ref.png --jobs 3
python3 scripts/make_sheet.py --brief <W>/brief.json --storyboard <T>/storyboard --out <T>/storyboard/sheet.png
```

- 每镜一张**首帧图**，全部以单角色参考图锁外观
- **参考图分两类**（车辆 / 道具页要用，见 `references/vehicle-pages.md`）：
  `character_refs`（或 `--ref a.png,b.png`，逗号分隔可多张）**只在 `guard=true` 的镜挂** ——
  空镜挂主角锚点会把主角"吸"回画面；`refs` **每镜都挂** —— 页面的固定物件定妆图放这里。
  两项都在 brief 顶层声明（§8），`gen_storyboard.py` 直接读，**不必再传 `--ref`**。
  路径相对 `brief.json` 所在目录解析；只给一项或缺省时行为与旧版一致。
- prompt 描述的是**一帧静态画面**（主体 + 姿态 + 景别/机位 + 光影 + 风格），不是运动过程
- **景别与朝向会被脚本提到 prompt 前部当硬指令**：`build_prompt()` 从 `scene` 里抽出
  `Close-up / Macro / Wide / Side view / FACING LEFT…` 等词，拼成 `FRAMING — follow exactly: …`
  与 `SCREEN DIRECTION — …`。埋在长句中间的景别词生图模型会当耳旁风（实测 16/163 镜被画成全身中景），
  见 `references/pitfalls.md` #23。**写 `scene` 时务必带上景别词与 `FACING LEFT/RIGHT`**，否则抽不到。

**出图后必须逐镜体检**（这一步不可省，批量作业时尤其不可省）：

```bash
python3 scripts/qa_storyboard.py --brief <W>/brief.json --out <W>/storyboard/qa.json \
    --storyboard <T>/storyboard --ref <W>/character/ref.png --jobs 4
# 只看上次结果：同一条命令加 --print
```

- 逐镜调视觉模型，对照 `scene` 核对：主角数量、有没有多出来的动物/人类、朝向、与参考图一致性、
  场景相符度、画面里有没有文字水印。判定不合格的镜次写进 `qa.json`，只重出这几张：
  `gen_storyboard.py --only shot07,shot12 --force`
- **重出后仍不达标、但用户确认可以接受的**（典型：模型做不到"只有喙"的极特写，只给到头部近景），
  用 `qa_storyboard.py --accept shot05,shot08` 记账，从 `summary.fail` 移出、记进 `summary.accepted`；
  `status.py` 会显示 `✅ N/N 接受M`。**不要在 G4 阶段为这种偏差返工**——那是 G1 改 `scene` 的事。
- **分镜板（sheet.png）只够看整体感觉**，看不住单镜里的景别错、多出来的小动物；两者都要做
- 重出前把旧图留底（`storyboard/_prev/shotNN.png`），重出后再跑一次 `qa_storyboard.py --only …`
  对比，新图没好转就回退
- **固定物件（车）的一致性 `qa_storyboard.py` 不查**，要另做两件事（口径见 `assets/vehicle-consistency.md`）：
  ① `qa_vehicle.py --brief <W>/brief.json --storyboard <T>/storyboard` 抽 7 镜问"是不是同一辆车"，
  **≥ 9/10 才退出码 0**（写 `<W>/storyboard/qa_vehicle.json`）；
  ② OCR 全扫一遍分镜图，抓车身上被生成出来的文字（实测出过 `UFAN` / `SHERPI CR840` 这类 logo 字）。

**汇总成复核页给用户**（批量模式下的 C6）：

```bash
python3 scripts/make_review.py --root <分类>/work --out <分类>/tmp/_review
```

- 把各项目的三视图/表情/参考图、分镜板、以及**所有 QA 不合格镜次放大列出**拼成一个自包含网页
- 图片全部拷成**同级 .jpg**（不建子目录、不用 `../` 相对路径），这样静态文件服务直接打开目录就能显示；
  用 `../page003/...` 这类上级路径会**图片全裂**（实测踩过）

## 5. 阶段 5：视频片段（G4，建议独立会话执行）

```bash
python3 scripts/gen_clips.py --brief <W>/brief.json --out <T>/clips
python3 scripts/review_clips.py --clips <T>/clips --out <T>/review
```

- **一镜一段**，分镜图作首帧，prompt 只写"动作：起 → 中 → 止"
- 请求时长取 `ceil(目标时长)`，后期裁剪到目标时长
- 生成很慢（单段 2–10 分钟），**放后台并分组并行**（`--group 1/3`）；分组并行只开 2–3 路，网关会排队
- **排队导致的超时 ≠ 生成失败**：实测排队 20 分钟触发客户端超时，事后查状态是 `succeeded`、算力只花了 8.8 秒。
  超时后先查任务状态（提交响应里的 `queue_position` 是排队长短），别急着重提交 —— 重提交只是再排一次队。
  详见 `references/pitfalls.md` #44
- **每段生成后逐段抽帧排查**（`review_clips.py` 出一张全片段拼板），重点看：有没有冒出第二只角色、有没有穿帮
- **只做 G4 的会话开工前**：确认 `brief.json` 与 `storyboard/shotNN.png` 齐备（`status.py` 一看便知），
  然后直接跑上面的命令即可，不需要重跑剧本与分镜。见 `references/staged-generation.md`。

**不要用"下一镜首帧当本镜尾帧"做双图锚定**：硬切时会把下一镜的构图拖进本镜，产生变形。单首帧 + 运动描述效果更稳。详见 `references/pitfalls.md`。

### 5.0 `motion` 写法（G4 唯一的自由文本，必须守规矩）

`gen_clips.py` 拼出的 prompt 就是 `style + GUARD + "Action: " + motion` —— `scene` 完全不参与，
**角色长什么样也不写进 prompt**（画面靠分镜首帧传）。所以 `motion` 是这一镜里唯一能改画面的自由文本，
写法一偏直接毁镜头。三条实测踩过的坑（详见 `references/pitfalls.md` #39–#42）：

1. **必须英文。** 中文散文 `motion` 会被生视频模型**当字幕烧进画面** —— 实测三例整段烧录
   （`医护人员把病人抬上救护车驶向医院`、`水泥用来修一条新路咯`、`天刚亮已经开着Q出发`），
   连 `画面Q版展示` 里的 "Q" 都被当字面文字画了出来。
   **开工前有护栏**：`gen_clips.py` 会扫即将生成的镜次，`motion` 含中文/日文/韩文就**警告并列出镜号**
   （`run_stage.sh --strict-motion` 透传、直接中止，新页面建议开着跑）。
   老页面里 page051–070 共 20 页 360 镜的 `motion` 仍是中文，重跑这些页的 G4 时留意日志首部的警告。
2. **`guard=true` 的镜次必须显式"钉住"主角**：写明位置 + 朝向 + "全程完整可见"。
   只写道具 / 车辆的运动会把主角挤出画外 —— 实测 7 页车辆页里 5 页的 `shot01` 丢了男孩，
   而分镜首帧里人明明在（纯 G4 丢的）。
3. **空镜慎用否定式。** 写 `avoids showing hands` / `An adult … cuts` 这类词反而会召唤出对应主体
   （实测 page048/shot07 冒出握刀的手、page050/shot07 冒出削皮的手）。空镜优先用**正向限定**
   （"画面内只有叶片、蛋壳和光"），并把否定句放进 `scene`（`gen_storyboard.py` 会用）。

其余写法约束：只写"起 → 中 → 止"，**一镜不超过 2–3 个连续动作**（塞 4 个以上必然糊成 PPT）；
机位句用统一模板，别各写各的；动作数与 `duration` 匹配。

### 三类"重出也救不回来"的镜次，按下面兜底

| 现象 | 兜底做法 |
|:---|:---|
| **空镜里冒出角色**（小仙子 / 小孩 / 第二只生物）：风格块里有 `Character designed like 2D anime…`，而 `guard:false` 没有角色块约束 | 换**去角色化**的风格变体（`Stylised 3D nature render …`）+ `scene` 写死 `still-life nature shot of a plant only: no character, no child, no fairy, no person, no animal`。注意这种镜的首帧是手工生成的，重跑 `gen_storyboard.py` 会复发 |
| **极特写被画成全身**（"只有喙 / 只有触角 / 只有胳膊"） | **裁切 + 网关超分**：从全身图裁出目标部位（16:9）→ `vosr-2.0` 超分 2×（请求**不能带 `aspect_ratio`**）→ 放到 1344×768。同一张图裁出来，角色 100% 一致；裁切别带进脸，带了会被体检判"与剧本不符" |
| **幼虫 / 生命周期阶段镜被判"空镜里出现角色"** | 这是 qa 工具的口径（`guard:false` 要求 0 只角色）。要么 `--accept` 记账，要么把 `EXACTLY ONE creature…` 唯一性护栏**自己写进 `scene`**（`guard:false` 时脚本不注入任何护栏） |

> 判"这一镜应不应该出现角色"要在写 `scene` 时就定，别等体检出来才发现 `guard` 与 qa 口径打架。

### 5.1 分机执行：G4 放服务器，G5 留本机

G4 是**纯网络 I/O**（读分镜图当首帧 → 请求网关 → 落盘 mp4），**不需要 GPU、不需要 TTS、不需要字体**，
所以本地电脑要关机时应该把它挪到常开的服务器上；G5 依赖本机 TTS 模型与字体，留在本机。
两台机器之间**只靠 git 传产物**，两侧都能及时看到对方进度。

```bash
# 服务器（一次性环境）：bash scripts/server_setup.sh
# 服务器每次：
scripts/sync_artifacts.sh pull                                     # 拿 G1–G3 产物
scripts/run_stage.sh --stage g4 --range 011 030 --jobs 3            # 服务器上跑；产物落 tmp/
# 本机：
scripts/sync_artifacts.sh push --stage inputs --range 011 030      # 剧本/角色/分镜推给服务器
#   → 从共享盘取回 tmp/pageNNN/clips/，看 tmp/pageNNN/review/all_clips.png 给用户确认
#     （分机模式下唯一不可省的检查点；sync_artifacts.sh push 已停用，见 §0.1）
scripts/run_stage.sh --stage g5 --range 011 030 --push
```

- **文件集只在 `sync_artifacts.sh` 里定义一份**（`inputs` / `g4` / `g5`），别在别处再抄。
  `parts/`（约 80MB/页）默认不入库，要传加 `--with-parts`；`final/`（约 40MB/页）才归档。
- **同一页的同一阶段不要两台机器同时跑**；令牌只在 `~/.macey/asset-config/*.yaml`（`chmod 700`），永不进 git。
- 完整分工、契约表、排错表见 **`references/split-g4-g5.md`**。

## 6. 阶段 6：字幕 / 配乐 / 配音

- 字幕：**不要依赖 ffmpeg 的 subtitles/drawtext**（本机 ffmpeg 常无 libass/drawtext）。用 PIL 渲成**透明 PNG**再 overlay。英文在上、中文在下，白粗体 + 黑描边。
  样式参数集中在 `scripts/subtitle_style.py`，烧录版与软字幕版**共用同一份**，不要在两处各写一套。
  **但 ASS 的字号要按播放器侧补偿**（libass 拿不到 `Helvetica Neue` 会回退到更窄的字体，照抄烧录版字号会又小又偏左）——
  写 Style 行时用 `st.ass_en_size()` / `st.ass_cn_size()`，居中用的 x 仍按烧录版字号量宽；详见 `references/pitfalls.md` 第 22 条。
  `make_subs.py`（烧录版）不用补偿系数，所以烧录版一个像素都不会变。
- **英文行超宽自动缩字号**（`subtitle_style.fit_en_size()`）：字幕是**单行固定字号居中**渲染的，
  句子一长宽度就超过画面，左右两端被画布裁掉（实测全库 1433 句里有 41 句 ≥ 画面宽度，最长 1718px / 画面 1344px）。
  规则：英文行量宽超过画面宽度的 `EN_MAX_WIDTH_RATIO`（98%）就**等比缩字号**，下限 `EN_MIN_SIZE_RATIO`
  （60% × 基准字号）；**不超宽的句子逐像素不变**，所以改完只需重合成"含超宽句的页"。
  选缩字号而不是折两行：纵向位置（`base_y` / `cn_y`）是按单行排的，折两行会压到中文行。
  阈值与策略只在 `subtitle_style.py`；烧录版与软字幕版共用，软字幕版对缩过的行在事件里加 `\fs` 覆盖 Style 字号
  （没缩的行不写 `\fs`，ASS 与旧版逐字节一致）。详见 `references/pitfalls.md` 第 33 条。
  自查（别靠抽帧碰运气）：`python3 scripts/check_subs_fit.py --root <分类>/work --report <分类>/work/_audit/subs_fit.md`
  —— 量每张字幕图的墨迹边界，被切/贴边会列出来，退出码非 0 即有问题。
- **字幕出两份产物**（`build_video.py` 一次生成）：
  - `final/movie.mp4` —— 字幕**烧录**进画面。发行用：任何播放器、任何平台都能看到字幕，不依赖播放器能力。
  - `final/movie.mkv` —— 内封 **ASS 软字幕轨**。二次创作用：字幕可开关、可直接替换，剪进别的项目时能整条摘掉。
  - 字幕源 `subs/movie.ass` 是纯文本（一行一句），按**实际成片时长**生成 → 改台词后重跑合成即可，不用手改时间码。
  - **字幕跟着配音走**（`build_video.sub_windows`，烧录版与 ASS 共用同一份窗口，别在两处各写一套）：
    字幕窗口 = 整镜窗口**整体后移「该句顺延量」**，右端再**伸到配音念完**（配音越过镜尾继续念时）；
    若挪过去撞上下一句字幕（后面有文字冲突），就在下一句字幕开头停住 —— 同一时刻屏幕上只有一处字幕。
    没顺延、也没越过镜尾的句子，字幕窗口与「整镜铺满」逐帧一致。
    变化清单：`python3 scripts/report_subtitle_sync.py` → `<分类>/work/_audit/subtitle_sync.md`。
  - 注意 **mp4 内封字幕（`mov_text`）不支持描边**、中文字体由系统定，观感弱；要保样式就用 mkv + ASS。
- 配乐：`make_music.py` 合成木琴风格 BGM，混音时压在人声之下（约 0.16 增益）。
- 配音：**先给用户候选样音让其试听确认**，不要自己替用户定。若本地无儿童 TTS，可给"内置童声 / 变调女声"等候选并说明局限。

### 6.1 配音（TTS）完整处理逻辑 → `references/tts-voice.md`

**这是"生成视频之后"的那一段，动手前必读。** 要点速览：

- **台词单一数据源**：从字幕脚本的 `LINES` 抽（`tts/scripts/lines.py`），配音脚本不许另抄一份。
- **时长约束**：`need = wav + 0.30 + 0.20`，目标 `wav + 0.5 ≤ 该镜目标时长`，合成时 `--fit --retries` 挑最短。
  **但不必死磕**：字幕跟随配音后（见上），轻微超出只是把镜头顺延 —— 实测 15 页最大顺延 0–1.01 s、
  成片 57–59.5 s，观感可接受；真正长的句子（7 s 塞 5 s 镜）会压到下一镜，需告知用户取舍。
- **引擎选型**：Kokoro（Apache-2.0 可商用，无原生童声需变调）/ F5-TTS（克隆最像小孩，本项目采用）/ XTTS v2（克隆稳但 **CPML 非商用**）。三类都要出候选给用户试听。
- **参考音**：来自用户素材最好；F5 参考音必须 ≤ 12s，超了会把参考末句续写进每一句开头。
  **≤ 12s 也不保险**：偶发句首续写，要逐句查"多出来的词"并剪句首（`tts-voice.md` §9.1）。
- **必须 ASR 回听**：TTS 的典型失败是漏读/读错词（The→A、cat→cap）。只信 ASR + 人工复核差异项；
  但**同音误判**（pear→pier、golden→gold and）不是缺陷，别白重录（`tts-voice.md` §9.2）。
- **批量与续跑**：MPS 串行，单进程 ≈ 44 s/句、3 进程并行 ≈ 1.1 min/句/进程；`--tts-retries` 可调
  （默认 4，赶工期用 2）。中断后用 `--only <缺的镜号>` 只补缺句，别整页重录（`tts-voice.md` §9）。
- **归档**：全部 TTS 资产集中放 `<repo>/kid-english/_env/tts/`，项目里只留最终采用的一份 `<项目>/voice/shotNN.wav`；
  试听 mp4 要 `+faststart`，对比页每张 `<video>` 要给 `poster`，否则未播放时是黑框。

## 7. 阶段 7：合成与验收

```bash
python3 scripts/build_video.py --brief <项目>/brief.json --project <项目>
```

**只改了画面 / 时长时，走这条最短路径**（配音、配乐、字幕时间轴全部沿用，别整段跑 G5）：

```bash
python3 scripts/make_subs.py --brief <W>/brief.json --out <T>/subs
python3 scripts/build_video.py --brief <W>/brief.json --project <T>
```

`run_stage.sh --stage g5` 会**重跑配音**：F5 换 take 就可能改变镜长，
把成片总时长顶到上限（page094 实测 58.28s → 59.81s，卡在 60s 护栏上）。
只改画面时不要用它，见 `pitfalls.md` #46。

**一次出两份成片**（同一条时间轴、同一套字幕）：

| 产物 | 用途 | 字幕形态 |
|:---|:---|:---|
| `final/movie.mp4` | 发行 / 给小孩看 | **烧录**进画面，任何播放器都能看到 |
| `final/movie.mkv` | 二次创作 / 归档 | 内封 **ASS 软字幕轨**，可开关、可替换 |

外加字幕源 `subs/movie.ass`（纯文本，一行一句）。

- `--no-soft` 只出 mp4（调画面时提速）；`--no-bgm` 不加配乐
- 软字幕版的底片（无字幕）在 `parts/clean/`，与烧录版同源，只是不叠字幕

验收清单：
- [ ] 总时长 = 目标时长（不超上限）
- [ ] 分辨率/帧率一致，字幕逐镜对齐
- [ ] **字幕不出画**：`check_subs_fit.py --root <分类>/work` 退出码 0（长句会缩字号，不能有贴边/被切）
- [ ] `final/movie.mkv` 确有字幕轨（`ffprobe` 看 `codec_type=subtitle`），用 IINA/VLC 打开能开关字幕
- [ ] 音频无削波（`mean_volume` / `max_volume` 检查）
- [ ] 逐段抽帧复看：无重复角色、无穿帮、屏幕方向连贯
- [ ] 把成片展示给用户

## 8. 剧本简报（brief）

所有脚本共用一个 brief JSON，**每个项目一份，固定放 `<项目>/brief.json`**（G2–G5 全部从它读参数，
所以它是分组之间的主交接文件）。`assets/brief.example.json` 是可直接复制的模板，字段含义：

| 字段 | 说明 |
|:---|:---|
| `title` / `target_duration` / `max_duration` | 片名与时长约束 |
| `screen_direction` | 屏幕方向锁定说明（给人看） |
| `style` | 风格块 + 光影块，全片逐字复用 |
| `character` | 角色块，全片逐字复用 |
| `character_refs` / `refs` | **参考图两类**（可选）：`character_refs` 只在 `guard=true` 的镜挂（缺省 `character/ref.png`），`refs` **每镜都挂**（车辆/道具定妆图）。相对 `brief.json` 所在目录解析，见 `references/vehicle-pages.md` |
| `shots[]` | 每镜：`id` / `duration` / `label`（运镜备注）/ `sub_en` / `sub_cn` / `scene`（首帧画面描述）/ `motion`（运动描述）/ `guard`（可选，缺省 `true`） |

`sub_en` / `sub_cn` 为 `null` 表示该镜无字幕。

**`guard` 字段（空镜开关）**：缺省 `true`，脚本会在 prompt 里加唯一性护栏
（`EXACTLY ONE character in the entire frame…`）+ 角色块，防模型复制出多只角色。
**当某一镜是"空镜"（画面上不应出现角色，如"蛋出现裂缝""道具特写""纯环境空景"）时必须写 `"guard": false`** ——
脚本会同时去掉护栏与角色块。只去掉护栏、保留角色块没用；护栏本身会把角色强塞进画面（见 `pitfalls.md` #21）。
空镜的 `scene` 里要显式写明"画面内没有任何动物"。

**硬约束**（脚本按此解析文件名，写错会直接找不到图/片段）：

- `shots[].id` 必须是 `shotNN` 形式（`shot01`、`shot02` …），对应 `storyboard/shotNN.png`、`clips/shotNN.mp4`。
- `sum(shots[].duration) <= max_duration`（本项目惯例 57.0s / 上限 60s）。
- 参考实例：`animals/work/page002/brief.json`（21 镜 / 57.0s）。

## 9. 配置与环境

**依赖**：`pillow`、`numpy`（字幕/拼图/配乐用）；`ffmpeg` / `ffprobe`。若系统 python 缺库，用项目虚拟环境或先 `pip install pillow numpy`。

**目录约定**（两个根，见 §0.1；`--root` = work 根，`--tmp` 缺省 `<root>/../tmp`）：
```
<分类>/work/pageNNN/   入库件：brief.json、script*.md、g1_review.md、pageNNN.png、
                    character/ref.png、storyboard/qa.json
<分类>/tmp/pageNNN/    产物：
  character/        三视图 turnaround.png、表情图 expressions.png（ref.png 在 work/）
  storyboard/       分镜图 shotNN.png、sheet.png（qa.json 在 work/）
  clips/            视频片段
  subs/             字幕 PNG（烧录用）+ movie.ass（软字幕源）
  music/            bgm.wav
  voice/            配音 wav（可选，存在则自动混入）
  parts/            中间产物（clean/ 为软字幕版底片）
  review/           抽帧复查板
  final/            成片：movie.mp4（烧录字幕）+ movie.mkv（软字幕）+ voice_mode.txt
```

生图/生视频走统一网关，凭据通过 `macey-skill-config.yaml` 配置（`gateway_url` / `upstream` / `api_token`）。
`scripts/api.py` 按下列顺序**逐项补齐**解析，先命中先赢，不硬编码地址或令牌：

1. 环境变量 `MACEY_VIDEO_GATEWAY_URL` / `MACEY_VIDEO_UPSTREAM` / `MACEY_VIDEO_API_TOKEN`（技能配置注入）
2. 环境变量 `macey__skills__kids_english_video__{gateway_url,upstream,api_token}`
3. 环境变量 `macey__skills__r218_video__{gateway_url,upstream,api_token}`
4. `~/.macey/asset-config/kids_english_video.yaml`
5. `~/.macey/asset-config/r218_video.yaml`（共享网关凭据，历史部署沿用）

第 3/5 项是**共享网关凭据回退**：同一台内网网关服务多个技能，凭据已由别的技能配置文件维护时不必重复填写。
全部落空时脚本报错并提示向用户索取，不会静默失败。

自检一条命令即可确认凭据可用：

```bash
python3 -c "import sys;sys.path.insert(0,'scripts');import api;g,u,_=api.load_config();print(g,u)"
```

## 10. 参考文档

- `references/staged-generation.md` — **分步生成规则（G1–G5 分组、跨会话接力、批量作业顺序）**：批量或多会话作业前必读
- `references/vehicle-pages.md` — **固定物件（工程车 / 道具）的跨镜一致性**：定妆图怎么出、brief 两类参考图、判分与全批顺序（车辆页必读）
- `references/throughput.md` — **阶段耗时与并行度实测**（生图网关各并发档延迟/吞吐、瓶颈排序、排产建议）：排产前必读
- `references/split-g4-g5.md` — **分机执行（G4 上服务器 / G5 留本机）**：分工理由、交接契约、git 同步规则、排错
- `references/checkpoints.md` — **各阶段用户确认检查点**（含提问格式模板、批量模式下的合并规则）
- `references/script-review.md` — 剧本审查与连贯性检测方法
- `references/tts-voice.md` — **配音（TTS）处理逻辑**：引擎选型 / 时长约束 / 参考音 / ASR 校验 / 套回成片 / 归档
- `references/prompts.md` — 风格块 / 角色块 / 三视图 / 表情图 / 分镜 prompt 模板
- `references/pitfalls.md` — 踩坑清单与修复手段
- `assets/brief.example.json` — 剧本简报模板（复制后改）
- `assets/vehicle-consistency.md` — **车辆一致性判分提示词**（跨镜 / 与定妆图 / 成片复核，可直接复制）

常用脚本速查：

| 脚本 | 用途 |
|:---|:---|
| `scripts/run_stage.sh` | **批量执行某一阶段**（`--stage g4\|g5\|all`，自带前置把关/失败隔离/时长护栏/日志） |
| `scripts/sync_artifacts.sh` | **产物 git 同步**（`push --stage inputs\|g4\|g5` / `pull` / `status`），分机执行用 |
| `scripts/server_setup.sh` | 服务器上跑 G4 的一次性环境初始化 + 连通性体检 |
| `scripts/status.py` | 打印各项目 G1–G5 完成度（`--json` 供脚本消费） |
| `scripts/make_progress.py` | **整批进度看板** HTML（左侧项目列表 + 右侧 G1–G5 详情，写 `<分类>/index.html`） |
| `scripts/_paths.py` | **两个根的唯一定义**（work 入库件 / tmp 产物），所有脚本共用 |
| `scripts/gen_character.py` | G2 三视图 / 表情图 / 单角色参考图 |
| `scripts/gen_storyboard.py` | G3 逐镜首帧图（`--only` / `--force` / `--jobs`；景别与朝向自动前置；参考图两类：`character_refs` 只挂 guard 镜、`refs` 每镜都挂） |
| `scripts/qa_storyboard.py` | **G3 逐镜体检**（视觉模型对照 `scene` 查多角色/多动物/朝向/景别/文字），产出 `qa.json` |
| `scripts/qa_vehicle.py` | **车辆页跨镜一致性体检**（抽 7 镜问"是不是同一辆车"，`score ≥ 9` 退出码 0），产出 `qa_vehicle.json` |
| `scripts/make_sheet.py` | G3 拼标注分镜板 |
| `scripts/make_review.py` | G3 汇总复核页（角色图 + 分镜板 + 不合格镜次，自包含同级图片） |
| `scripts/gen_clips.py` | G4 逐镜视频（`--only` / `--group i/n` / `--force` / `--strict-motion`） |
| `scripts/review_clips.py` | G4 抽帧拼板复查 |
| `scripts/bench_gateway.py` | 测生图网关各并发档的延迟/吞吐，用来定 `--jobs`（见 `references/throughput.md`） |
| `scripts/make_subs.py` | G5 渲双语字幕透明 PNG（烧录用） |
| `scripts/subtitle_style.py` | **字幕样式唯一来源**（字体/字号/描边/位置/**超宽自动缩字号**），被 `make_subs.py` 与 `build_video.py` 共用 |
| `scripts/check_subs_fit.py` | 字幕图宽度自查：量墨迹边界，列出被切/贴边的行（交付前自查） |
| `scripts/build_video.py` | G5 合成成片：`final/movie.mp4`（烧录字幕）+ `final/movie.mkv`（内封 ASS 软字幕） |

配音的实现脚本与资产在仓库根 `<repo>/kid-english/_env/tts/`（`README.md` 有环境与模型清单），技能目录里只放逻辑说明。