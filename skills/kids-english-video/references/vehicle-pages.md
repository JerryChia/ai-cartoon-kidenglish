# 固定物件（车辆 / 道具）的跨镜一致性

**什么时候用**：页面里有一个**反复出现、且必须"同一件"的固定物件** —— 工程车（扫地车/消防车/挖掘机…）、
同一条船、同一辆自行车、同一个篮子。判定标准：观众能认出"这是同一辆/同一件"，
而它又比主角更"复杂"（配色 + 涂装 + 多个部件），光靠 `scene` 文字描述锁不住。

主角（人 / 动物）的一致性靠 `character/ref.png`，本文讲**主角之外的那个物件**怎么锁。
实测结论（2026-10-23，page094 扫地车，18 镜）：

| 做法 | 跨镜"同一辆车"判分 | 构图 |
|:---|:---:|:---|
| 只靠 `scene` 文字（现状） | **2/10** | 正常 |
| G4 的 motion 里加车的文字描述 | 2/10 | 正常 |
| G4 把车定妆图当 `refs` | 10/10 | **被带偏**（车变大、机位变低，与分镜首帧像素差 61–68 vs 25–29） |
| G4 把本镜首帧当 `refs` | 2/10 | 正常 |
| **G3 分镜阶段每镜挂车定妆图** | **10/10** | 正常（每镜自己的景别仍在） |

结论：**车必须锁在分镜阶段（G3），不能锁在生视频阶段（G4）**。
G4 的 `refs` 会连构图一起改（生视频模型把 ref 当"整幅构图参考"），
分镜阶段的 ref 只锁"这件东西长什么样"，景别由 `scene` 的硬指令管 —— 两者不打架。

## 一、每页先出一张车定妆图（G2b）

产物位置（和角色锚点同一套约定）：

| 文件 | 性质 | 用途 |
|:---|:---|:---|
| `<W>/pageNNN/vehicle/ref.png` | **入库件**（进 git） | G3 每镜挂的参考图 |
| `<T>/pageNNN/vehicle/turnaround.png` | 产物（不入库） | 四视图，给人看设计 |

生成要点（prompt 模板见 `prompts.md` §5.1）：

1. **单张 3/4 视角、整车在画、无文字**，不要用四视图当 ref —— 四视图会诱导分镜里出现多辆车。
2. **带街景底，不要白底**。实测：白底定妆图当分镜 ref 会把分镜背景**带成灰底**（分镜背景被 ref 污染）；
   用本页已有的分镜裁切图当参考生成、保留街景，背景就正常。
3. 生成时把**本页分镜里裁出来的车身图**当 `refs`（同片同款）—— 或者反过来：先出定妆图、
   再让分镜挂它。第一批页面（page083–102）是"先有分镜、后补定妆图"，所以走裁切图这条路。
4. **车身文字是同一类违规**：旧分镜车身上被生成出小 logo 字（OCR 出 `UFAN` / `SHERPI CR840`）。
   挂上"无文字定妆图"后消失 —— 定妆图自己必须无字，`scene` 里也要写 `no text, no labels`。
5. 定妆图存成**实体文件**（不是软链）：每页的车不一样，不存在"多页共用一辆车"的情况；
   若某系列确实共用（同一辆车贯穿 20 页），就放 `<分类>/work/vehicles/<id>.png`、页内留相对软链，
   与 `characters/` 同一套做法（见 `kid-english/README.md` §5.1）。

## 二、`brief.json` 声明两类参考图

```jsonc
{
  "character_refs": ["character/ref.png"],   // 只在 guard=true 的镜挂（空镜挂主角锚点会把主角"吸"回画面）
  "refs": ["vehicle/ref.png"]                // 每镜都挂 —— 空镜里出现的往往正是车
}
```

- 路径相对 `brief.json` 所在目录（即 `<W>/pageNNN/`）解析。
- **空镜也必须挂车**：车辆页的空镜是"刷子特写 / 轮子特写 / 驾驶室特写"，
  画面里出现的正是车本身，不挂就会各长一副样子。
- `--ref a.png,b.png` 可临时覆盖 `character_refs`（逗号分隔多张）；两者都缺省时回落到
  `<out>/../character/ref.png`，与旧版行为一致。
- `stages[].ref`（多形态角色）语义不变：替换 `character_refs`，`refs` 照挂。
- `gen_storyboard.py` 只在 `guard=true` 时注入主角锚点，`refs` 不受 guard 影响。

## 三、G3 命令与复验三件套

```bash
python3 scripts/gen_storyboard.py --brief <W>/brief.json --out <T>/storyboard --jobs 3
python3 scripts/make_sheet.py     --brief <W>/brief.json --storyboard <T>/storyboard --out <T>/storyboard/sheet.png
python3 scripts/qa_storyboard.py  --brief <W>/brief.json --out <W>/storyboard/qa.json \
        --storyboard <T>/storyboard --ref <W>/character/ref.png --jobs 4
```

`refs` 从 brief 读，**不必再传 `--ref`**（`--ref` 只覆盖主角锚点）。

1. **跨镜一致性判分**（本文档的核心验收，`qa_storyboard.py` 不查车）：
   ```bash
   python3 scripts/qa_vehicle.py --brief <W>/brief.json --storyboard <T>/storyboard
   ```
   抽 7 镜（首 + 均匀取样 + 末）问"是不是同一辆车"，写 `<W>/storyboard/qa_vehicle.json`，
   **`score ≥ 9` 且 `same_vehicle=true` 才退出码 0**；不够就补定妆图后重出（重出前留底 `storyboard/_prev/`）。
   口径与用法见 `assets/vehicle-consistency.md`。
2. **`qa_storyboard.py`**：主角数量 / 朝向 / 景别 / 场景相符 / 有无文字，出口 `summary.fail == 0`。
3. **OCR 扫文字**：18 张分镜全扫一遍（`ocrtext` 之类的本地 OCR），车身上的生成文字就靠这一步抓。
   注意**成片**的 OCR 一定会读到烧录字幕，只能用来扫分镜图 / 软字幕底片（`parts/clean/`）。

## 四、G4 / G5 注意

- **G4 不要挂车的 `refs`**（会把构图带偏），分镜首帧已经锁好了车；`motion` 里也不用写车的文字描述（无效）。
- **只改画面时别整段跑 G5**：`run_stage.sh --stage g5` 会重跑配音，
  2 句换了 take 就可能把成片时长顶到上限（page094 实测 58.28s → 59.81s，逼近 60s 护栏）。
  只改画面/时长的正确路径：
  ```bash
  python3 scripts/make_subs.py --brief <W>/brief.json --out <T>/subs
  python3 scripts/build_video.py --brief <W>/brief.json --project <T>
  ```
  配音与配乐沿用已有文件（`<T>/voice/`、`<T>/music/`），时长与字幕对齐都不动。见 `pitfalls.md` #46。
- G4 重出前把旧片段留底（`<T>/clips/_prev/`），重出后 `review_clips.py` 再看一遍拼板。

## 五、全批作业顺序（20 页车辆页）

1. **先定设计**：拿一页做试点（`page094` 就是试点页），出定妆图 → 重出分镜 → 判分 → 确认设计。
2. 其余每页：挑一镜**整车完整可见、画面里没有人**的参考镜 → 生成 `<W>/pageNNN/vehicle/ref.png`
   （单车、无文字、街景底）→ brief 顶层写 `refs`（车定妆图）与 `character_refs`（角色锚点，见 pitfalls #47）。
   ⚠️ 参考镜别用带角色/人物的镜：车定妆图每镜都挂（含空镜），会把主角"吸"回空镜画面。
3. 逐页重出分镜（`--jobs 3`，18 镜约 3–4 分钟/页）→ 复验三件套 → 有问题单镜 `--only shotNN --force`。
4. 逐页重出片段（G4，`run_stage.sh --stage g4 --pages pageNNN --force --jobs 3`）：
   单段 3–7 分钟、并发 3 → **18 镜约 15–20 分钟/页**，20 页 ≈ 6–8 小时，排产见 `throughput.md`。
5. 重合成走"只改画面"路径（本文档 §四），**不要**整段跑 G5。
6. 成本参考：20 张定妆图 + 360 张分镜 + 360 段片段。

### 083–102 这一批的可直接执行版本

定妆图与 brief 已经入库（`5dc4714`），服务器上只要 `git pull` 就能开跑：

```bash
SKILL=<repo>/kid-english/skills/kids-english-video
PAGES=<repo>/kid-english/vehicles-transport/work  # 入库件（git 里）
TMP=<repo>/kid-english/tmp/vehicles-transport    # 产物（不入库，G5 在本机跑）

# G3：分镜重出 + 两套体检（约 3–4 小时）
for p in $(seq -w 83 102); do
  python3 $SKILL/scripts/gen_storyboard.py --brief $PAGES/page$p/brief.json \
          --out $TMP/page$p/storyboard --ref $PAGES/page$p/character/ref.png --jobs 3 --force
  python3 $SKILL/scripts/make_sheet.py --brief $PAGES/page$p/brief.json \
          --storyboard $TMP/page$p/storyboard --out $TMP/page$p/storyboard/sheet.png
  python3 $SKILL/scripts/qa_storyboard.py --brief $PAGES/page$p/brief.json \
          --out $PAGES/page$p/storyboard/qa.json --storyboard $TMP/page$p/storyboard \
          --ref $PAGES/page$p/character/ref.png --jobs 4 --force
  python3 $SKILL/scripts/qa_vehicle.py --brief $PAGES/page$p/brief.json --storyboard $TMP/page$p/storyboard
done

# G4：片段重出（约 6–8 小时；3 组并行 + 补漏 + 拼板）
bash $SKILL/scripts/run_stage.sh --stage g4 --range 083 102 --jobs 3 --force --root $PAGES --tmp $TMP
```

- `qa_vehicle.py` 退出码 1 的页：换/补车定妆图后 `--only` 重出那几镜，再跑一遍。
- `qa_storyboard.py` 的 `qa.json`（`fail==0`）与 `qa_vehicle.json` 都是入库件，用 `git add -f` 提交
  （`work/page*/storyboard/*` 被 `.gitignore` 忽略，和 `qa.json` 一样处理）。
- 服务器要能连生图网关（G3/G4）**和视觉模型**（两个 QA 脚本读 `qa_storyboard.load_vision_config`：
  环境变量或 yaml 里的 url/key/model），`server_setup.sh` 只体检网关，视觉那条要自己确认。
- G5 不在服务器跑：把 `$TMP/pageNNN/clips/` 拿回本机，走 §四 的
  `make_subs.py` + `build_video.py`（配音/配乐/字幕时间轴沿用，成片时长不变）。

## 六、自查清单

- [ ] 每页有 `<W>/pageNNN/vehicle/ref.png`（单张 3/4、带街景底、无文字、整车在画）
- [ ] `brief.json` 有 `character_refs` 与 `refs` 两项，路径相对 brief 解析得到
- [ ] 重出分镜后跨镜一致性 ≥ 9/10，`qa_storyboard.py` fail=0，OCR 无文字
- [ ] G4 未挂车的 `refs`；G4 重出前后各看一次 `review/all_clips.png`
- [ ] 成片重合成走 `make_subs.py` + `build_video.py`，总时长未超上限
- [ ] `work/pageNNN/vehicle/ref.png` 已入库（`git add` 显式加，别漏）