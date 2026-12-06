# 小蝴蝶 Bella · 蝴蝶的生命周期（二）从蛹到蝴蝶 / The life cycle of a butterfly (Part 2: From Cocoon to Butterfly)

> **v3（两页拆分版）** · 依据：`_prev_split/script_v2.md`（20 镜 / 57.0s 单页版，保留不删）
> 海报唯一台词源：`pages/page034/page034.png`「32 关于蝴蝶可以教的英语（拓展阅读）」19 句英文 + 19 句中文，**逐字照抄、不增删**。
> 上篇 `pages/page034`（海报 1–10 句：出场 → 产卵 → 毛虫出壳 → 取食 → 蜕皮 → 结蛹）
> 下篇 `pages/page034b`（海报 11–19 句：蛹 → 破茧 → 展翅 → 吸蜜 → 小仙女 → 收束）

## 一、为什么要拆两页（实测账）

| 项 | 数字 |
|:---|:---|
| 海报 19 句 / 词数 | 174 词（全系列最密：中位 89 词，第二名 130 词） |
| 单页版实测配音（0.9 语速） | **81.0s**，成片 66.17s，末尾 4 句被片尾切掉 |
| 逐句固定留白 | 0.5s（lead 0.30 + tail 0.20）× 20 镜 = 10s |
| 结论 | 单页在系列语速下需要 ~79s，**物理上塞不进 60s**；即使按全系列中位语速（0.37 s/词）也要 ~74s |
| 拆句能省多少 | 长句按从句拆开重录，实测省 12%–49%（整页 81.0s → **66.5s**，省 18%） |
| 60s 上限 | 经用户确认**只是项目惯例**（平台可接受 >60s）；本版仍把两页都压在 60s 内 |

**决策（用户 2026-10-17 确认）**：走「拆两页、保持 0.9 语速」，不动全系列唯一的慢速童声语速（另一条路是单页 + 合成语速 1.3，会使本页比全系列最快页还快 ~15%，已否决）。

## 二、页面切分与承接

- 切分点取原 20 镜的第 10/11 镜之间：**上篇末镜 = 毛虫吐丝结蛹（蛹已成形、悬在枝下）**，**下篇开场 = 蛹静悬枝下的空镜**（原 shot11，无台词），叙事上正好是「茧里会发生什么」的钩子。
- 屏幕方向、场景、guard 口径、分镜四要素**全部沿用 v2**（见 `_prev_split/script_v2.md` §二/§三），本版只改：镜数、逐镜时长、配音合成方式、长镜运动描述补两拍。
- `screen_direction`：下篇（page034b）：同一株宽叶植物（叶片与蛹恒在画面 LEFT，草径在画面 RIGHT），开场空镜承接上篇末镜『蛹已成形、悬在枝下』；S01–S09 朝左（蛹 → 破茧 → 展翅 → 吸蜜 → 小仙女 → 回望巢叶）；S10 是全片唯一一次反向，用『原地转身』明确交代，之后朝右飞过草地小径飞向阳光、镜头拉远。

## 三、分镜表（10 镜 / 44.74s）

时长 = **配音 wav + 0.5（lead/tail）+ 呼吸留白**，逐镜满足硬约束 `wav + 0.5 ≤ 镜时长`。

| 新镜号 | 原镜号 | 时长 | 留白 | 素材请求 | 字幕（海报原句） | 运动描述摘要 |
|:--:|:--:|--:|--:|:--:|:---|:---|
| shot01 | shot11 | 2.60s | 0.00s | 沿用 | （空镜，无字幕） | The chrysalis sways a very little in the breeze, a soft highlight trav… |
| shot02 | shot12 | 5.01s | 1.40s | **重出 req 6s** | Inside this cocoon, amazing changes happen. | The amber glow inside the chrysalis swells and fades twice, the tiny m… |
| shot03 | shot13 | 4.02s | 1.40s | **重出 req 5s** | It's like a magic transformation. | The chrysalis quivers once, the thin golden line flashes and a hairlin… |
| shot04 | shot14 | 5.51s | 1.40s | **重出 req 6s** | Finally, a beautiful butterfly emerges from the cocoon. | Bella pushes her body clear of the shell, steadies herself on the empt… |
| shot05 | shot15 | 4.58s | 1.40s | **重出 req 5s** | It spreads its wings and is ready to fly. | Bella opens both wing pairs all the way out, shivers them once to dry … |
| shot06 | shot16 | 5.65s | 1.40s | **重出 req 6s** | The butterfly has bright colors and patterns on its wings. | The wing tilts slowly so the white spots and orange panels catch the l… |
| shot07 | shot17 | 5.59s | 1.40s | **重出 req 6s** | It can fly from flower to flower, drinking nectar. | Bella sips once, lifts off the daisy and drifts leftwards to the red b… |
| shot08 | shot18 | 4.01s | 1.40s | **重出 req 5s** | Just like a little fairy in the garden. | Bella floats upward and leftwards over the daisies with slow deep wing… |
| shot09 | shot19 | 4.75s | 1.41s | **重出 req 5s** | So, that's the life cycle of a butterfly. | Bella turns her head slowly back towards the empty chrysalis case and … |
| shot10 | shot20 | 3.02s | 1.40s | 沿用 | Isn't it amazing? | Bella finishes her turn on the spot, swinging her head and body from l… |

## 四、配音合成规格（拆句表）

引擎：F5-TTS 克隆 + `ref/clone/ref_ant.wav`（ref_text 8 句）· `--speed 0.90` · 每段从句 3 个 seed 取最短（慢从句二轮再补 6 个 seed）· 段间拼 0.06s 静音。
**每镜一条 wav**（整句 = 该句各从句按顺序拼接，逐字等于海报原句），字幕仍是整句，**一句一镜一字幕不变**。

| 镜号 | 海报原句 | 拆成从句 | 实测 |
|:--:|:---|:---|--:|
| shot02 | Inside this cocoon, amazing changes happen. | Inside this cocoon, amazing changes happen. | 3.11s |
| shot03 | It's like a magic transformation. | It's like a magic transformation. | 2.12s |
| shot04 | Finally, a beautiful butterfly emerges from the cocoon. | Finally, a beautiful butterfly emerges ｜ from the cocoon. | 3.61s |
| shot05 | It spreads its wings and is ready to fly. | It spreads its wings and is ready to fly. | 2.68s |
| shot06 | The butterfly has bright colors and patterns on its wings. | The butterfly has bright colors ｜ and patterns on its wings. | 3.75s |
| shot07 | It can fly from flower to flower, drinking nectar. | It can fly from flower to flower, drinking nectar. | 3.69s |
| shot08 | Just like a little fairy in the garden. | Just like a little fairy in the garden. | 2.11s |
| shot09 | So, that's the life cycle of a butterfly. | So, that's the life cycle of a butterfly. | 2.85s |
| shot10 | Isn't it amazing? | Isn't it amazing? | 1.12s |

## 五、生成参数（G3/G4）

- 生图/生视频：沿用 v2 的 `style` / `character` / `scene` / `guard` 口径，**首帧分镜图直接复用**（上篇用原 shot01–10，下篇用原 shot11–20 重编号为 shot01–10），不重新出图。
- 素材时长：`gen_clips.py` 按 `ceil(镜时长)` 请求；实测网关支持长片段（请求 8s 返回正好 8.000s），长句独占一镜、不再拆镜头。
- 长镜（>4.5s）的运动描述已补成「两拍」，避免模型用 8s 只演 3s 的动作（见 brief 的 `motion`）。
- 需要重出素材的镜见下节；其余镜沿用原片段。

## 六、待办

- [ ] 配音重录完成 + ASR 校验（见 §四）
- [ ] 重出 §三 标「重出」的镜次片段（`gen_clips.py --only … --force`）
- [ ] G5：字幕 / 配乐 / 合成（`make_subs.py` `make_music.py` `build_video.py`）
- [ ] 时序审计（`audit_voice_cuts.py`）+ 成片回听
- [ ] 归档配音资产 + 刷新看板（`make_progress.py`）

## 七、验收口径

- [ ] 每句 `wav + 0.5 ≤ 镜时长`（本版已按实测逐镜排定）
- [ ] 成片时长 = 逐镜时长之和；两页均 < 60s
- [ ] `audit_voice_cuts.py` 本页残留 0（无截断、无漂移）
- [ ] ASR 回听逐句与海报原句等价（含参考音泄漏检查）
- [ ] 分镜/片段抽查：与 v2 同镜同画面，无新增角色

## 八、完成记录（2026-10-17）

- 成片：`final/movie.mp4` **44.76s**（9 句配音 · 顺延 0 句 · 变速 0 句，收在 43.14s）
- 片段重出 8 镜（shot02–shot09；shot01 空镜与 shot10 沿用 3.04s 旧片段）：shot02 6.58s、shot03 5.17s、shot04 6.58s、shot05 5.17s、shot06 6.58s、shot07 6.58s、shot08 5.17s、shot09 5.17s
- 配音：本页 9 句合计 25.0s，全部 ASR 逐字通过
- 审计：`pages/_audit/voice_cuts.json` → 本页 residual 0 / shifted 0 / sped 0
- 端到端回听：成片音轨 ASR **66/66 词与海报原句逐字一致**（无漏字、无切断）
- 目检：`review/all_clips.png`（10 段 × 3 帧）承接关系正确：蛹 → 蛹内透光 → 金线开裂 → 破茧 → 展翅 → 翅纹 → 吸蜜 → 小仙女 → 回望 → 转身飞向阳光（全片唯一反向）
