# 小蝴蝶 Bella · 蝴蝶的生命周期（一）从卵到毛虫 / The life cycle of a butterfly (Part 1: From Egg to Caterpillar)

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
- `screen_direction`：上篇（page034）：花园深处的花丛与巢叶（宽叶植物 + 白色小雏菊 + 红花，卵就产在这株植物的叶背上）恒在画面 LEFT，绿草地小径与远处阳光草坪恒在画面 RIGHT。S01 承接 p033 末镜的朝左方向（Bella 从白雏菊上飞起 → 朝左飞向宽叶植物）；S01–S10 全片朝左（出场 → 产卵 → 卵簇特写 → 毛虫出壳 → 取食 → 蜕皮 → 结蛹）。上篇末镜（结蛹）停在『蛹已成形、悬在枝下』，作为下篇（page034b）开场的接住点。

## 三、分镜表（10 镜 / 52.41s）

时长 = **配音 wav + 0.5（lead/tail）+ 呼吸留白**，逐镜满足硬约束 `wav + 0.5 ≤ 镜时长`。

| 新镜号 | 原镜号 | 时长 | 留白 | 素材请求 | 字幕（海报原句） | 运动描述摘要 |
|:--:|:--:|--:|--:|:--:|:---|:---|
| shot01 | shot01 | 7.40s | 0.60s | **重出 req 8s** | Hello kids! Today, let's learn about the wonderful life cycle of a butterfly. | Bella beats her wings twice and lifts clear of the daisies, gliding le… |
| shot02 | shot02 | 4.22s | 0.60s | **重出 req 5s** | A butterfly starts its life as a very tiny egg. | Bella lowers her head and taps the cluster of eggs once with the tip o… |
| shot03 | shot03 | 4.89s | 0.60s | **重出 req 5s** | It's so small that you might need to look very carefully to see it. | The leaf sways very slightly in the breeze and the sunlight glides acr… |
| shot04 | shot04 | 3.63s | 0.60s | **重出 req 4s** | Just like a little surprise waiting to hatch. | The nearest egg shivers once, its faint inner glow brightens and fades… |
| shot05 | shot05 | 3.56s | 0.60s | **重出 req 4s** | Then, from the egg comes a caterpillar. | The little caterpillar pushes its head clear of the shell, drags the r… |
| shot06 | shot06 | 6.22s | 0.60s | **重出 req 7s** | The caterpillar is hungry all the time and it eats a lot of leaves. | The caterpillar crawls a short way along the leaf edge, bites several … |
| shot07 | shot07 | 2.87s | 0.60s | 沿用 | It grows bigger and bigger. | The caterpillar stretches its body out long, then pulls itself togethe… |
| shot08 | shot08 | 6.02s | 0.60s | **重出 req 7s** | Sometimes, the caterpillar even molts its skin because it's growing so fast. | The caterpillar arches and pushes, the old skin slips backwards down i… |
| shot09 | shot09 | 6.57s | 0.60s | **重出 req 7s** | For example, a Monarch caterpillar has stripes and can be quite colorful. | The striped body flexes once, the rings of colour ripple from left to … |
| shot10 | shot10 | 7.03s | 0.60s | **重出 req 8s** | After some time, the caterpillar makes a special cocoon or chrysalis around itself. | The caterpillar rocks gently and loops strand after strand of white si… |

## 四、配音合成规格（拆句表）

引擎：F5-TTS 克隆 + `ref/clone/ref_ant.wav`（ref_text 8 句）· `--speed 0.90` · 每段从句 3 个 seed 取最短（慢从句二轮再补 6 个 seed）· 段间拼 0.06s 静音。
**每镜一条 wav**（整句 = 该句各从句按顺序拼接，逐字等于海报原句），字幕仍是整句，**一句一镜一字幕不变**。

| 镜号 | 海报原句 | 拆成从句 | 实测 |
|:--:|:---|:---|--:|
| shot01 | Hello kids! Today, let's learn about the wonderful life cycle of a butterfly. | Hello kids! Today, ｜ let's learn about the wonderful life cycle of a butterfly. | 6.30s |
| shot02 | A butterfly starts its life as a very tiny egg. | A butterfly starts its life as a very tiny egg. | 3.12s |
| shot03 | It's so small that you might need to look very carefully to see it. | It's so small ｜ that you might need to look very carefully to see it. | 3.79s |
| shot04 | Just like a little surprise waiting to hatch. | Just like a little surprise waiting to hatch. | 2.53s |
| shot05 | Then, from the egg comes a caterpillar. | Then, from the egg comes a caterpillar. | 2.46s |
| shot06 | The caterpillar is hungry all the time and it eats a lot of leaves. | The caterpillar is hungry all the time and it eats a lot of leaves. | 5.12s |
| shot07 | It grows bigger and bigger. | It grows bigger and bigger. | 1.77s |
| shot08 | Sometimes, the caterpillar even molts its skin because it's growing so fast. | Sometimes, the caterpillar even molts its skin ｜ because it's growing so fast. | 4.92s |
| shot09 | For example, a Monarch caterpillar has stripes and can be quite colorful. | For example, a Monarch caterpillar has stripes ｜ and can be quite colorful. | 5.47s |
| shot10 | After some time, the caterpillar makes a special cocoon or chrysalis around itself. | After some time, the caterpillar makes a special cocoon ｜ or chrysalis around itself. | 5.93s |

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

- 成片：`final/movie.mp4` **52.48s**（10 句配音 · 顺延 0 句 · 变速 0 句，收在 51.61s）
- 片段重出 9 镜（shot01/02/03/04/05/06/08/09/10；shot07 沿用 3.04s 旧片段）：shot01 8.00s、shot02 5.17s、shot03 5.21s、shot04 4.46s、shot05 4.46s、shot06 7.29s、shot08 6.58s、shot09 7.29s、shot10 8.00s
- 配音：19 句拆 26 段从句重录（0.9 语速不变），本页 10 句合计 36.4s；shot01 第 2 段从句曾把参考音末句 "I need a new way." 续写在句首（8 个 seed 里 6 个都漏），换 seed 取到干净 take（5.97s → 4.62s）
- 审计：`pages/_audit/voice_cuts.json` → 本页 residual 0 / shifted 0 / sped 0
- 端到端回听：成片音轨 ASR **108/108 词与海报原句逐字一致**（无漏字、无切断）
- 目检：`review/all_clips.png`（10 段 × 3 帧）画面与 v2 同镜一致，无新增角色
