# 阶段 6 深化：配音（TTS）处理逻辑

> 前置：**无配音成片已经跑通**（视频片段 + 字幕 + 配乐都对了），现在补人声。
> 本文是实战沉淀：三类本地 TTS 引擎全部跑通后的选型结论，以及「候选合成 → 回听校验 → 用户试听确认 → 套回成片 → 归档」的完整流水线。
> 实现脚本不在技能目录里，在仓库根 `<repo>/kid-english/_env/tts/scripts/`；配套资产在 `<repo>/kid-english/_env/tts/`。技能只描述逻辑与约束。

---

## 1. 单一数据源：台词只定义一处

台词**只在字幕脚本里定义一次**（`make_subs.py` 从 `[W]/brief.json` 读，[W] = `<分类>/work/pageNNN`）。
配音脚本**不许自己再抄一份**——两份台词会漂移，且改台词时要改两处。

```bash
python3 <repo>/kid-english/_env/tts/scripts/lines.py --out voice_lines.json
# → {"01": "Today, let's talk about the cat.", "02": "...", ...}
```

- 无台词的镜（本例 14 / 15 / 18）不出现，这些镜在成片里用等长静音轨补齐。
- 配音文件命名 **`shotNN.wav`**，`build_video.py` 按镜号自动混入，无需改合成脚本。
- 先核对一遍「镜号集合」与分镜一致，再去合成（错一个镜号 = 白录一遍）。

## 2. 时长硬约束（开工前先算，别等合成完才发现超标）

`build_video.py` 里每镜的音频段长度是：

```
need = wav时长 + LEAD_SILENCE(0.30) + TAIL(0.20)
```

`need > 该镜目标时长` ⇒ 该镜被拉长、总时长上涨。成片上限 60s ⇒

> **每句必须满足 `wav时长 + 0.5 ≤ 该镜目标时长`**

做法：
1. 把「逐镜目标时长表」抄进 brief，顺便算出每句允许的 wav 上限；
2. 合成时开 `--fit`（按时长换种子重试取最短）+ `--retries`；
3. 合成完**先量 wav 时长**再出试听，超标的重录，不要指望后期变速救。

参考数据（21 镜 / 57.0s 那一版）：01:3.4 02:3.2 03:2.8 04:2.8 05–10:2.2×6 11:3.2 12:2.6
13:3.0 14:2.6 15:2.8 16:3.0 17:3.0 18:2.4 19:3.0 20:3.0 21:3.0。

## 3. 引擎选型

三类都跑通过，按「许可 / 童声像不像 / 省事程度」三轴选：

| 引擎 | 权重体积 | 许可 | 原生童声 | 结论 |
|:---|:---|:---|:---|:---|
| **Kokoro-82M** | ONNX 325MB | Apache-2.0 **可商用** | ❌ 53 个音色无童声，只能变调逼近 | 最稳最省事（`af_sky +18%` 最佳），音色略薄 |
| **F5-TTS v1 Base** | 1.35GB + 54MB 声码器 | 代码 MIT / 权重 CC-BY-NC | ✅ zero-shot 克隆 | 音色最像小孩；**本项目最终采用** |
| **XTTS v2** | 1.87GB | **CPML 非商用** | ✅ 克隆 | 复刻人声时 ASR 表现最好（18/18），商用需避开 |

**选型顺序建议**：
1. 商用且不挑音色 → Kokoro（变调补童声）。
2. 要"像某个具体小孩" → F5-TTS 克隆（有参考音就克隆，没有就用儿童语料拼参考音）。
3. 只做内部 demo、追求最稳 → XTTS v2（但要背 CPML 的许可包袱）。
4. **无论选哪个，都必须给用户候选试听**（见 §6），不要自己替用户定音色。

## 4. 环境与模型（三个独立 venv，别混装）

```bash
cd <repo>/kid-english/_env/tts
python3.12 -m venv kokoro-venv && ./kokoro-venv/bin/pip install -r requirements-kokoro.txt
python3.12 -m venv f5-venv     && ./f5-venv/bin/pip     install -r requirements-f5.txt
python3.12 -m venv xtts-venv   && ./xtts-venv/bin/pip   install -r requirements-xtts.txt
```

模型体积大、**不进 git**，按 `tts/README.md` §3 的表格自行放置。要点：

- Kokoro：`models/kokoro-v1.0.onnx` + `voices-v1.0.bin` + 单音色 `voices_raw/*.bin`。
- F5：`models/f5/model_1250000.safetensors` + `models/vocos/`（声码器）。
- XTTS v2：coqui 下载器硬编码 huggingface.co，**必须预填**到
  `~/Library/Application Support/tts/tts_models--multilingual--multi-dataset--xtts_v2/`，并 `COQUI_TOS_AGREED=1`；
  `transformers` 钉在 `4.57.1`（更高版本与 coqui-tts 冲突）。
- 国内网络 `export HF_ENDPOINT=https://hf-mirror.com`；长连接易被掐断，用 `rdl.py` / `qdl.sh` 分块续传
  （`rdl.py` 的 Range 必须用 `base + fh.tell()`，否则最后一块会写到文件开头）。
- `asr_check.py` / `make_demo.py` / `make_compare_page.py` 用的是**项目 venv**（要 PIL + mlx_whisper），不是 TTS venv。

## 5. 儿童参考音怎么来

克隆类引擎（F5 / XTTS）的质量几乎全由**参考音**决定。三条路：

| 来源 | 做法 | 评价 |
|:---|:---|:---|
| 用户给的视频/音频 | `build_clone_ref.py --preset ant` 按时间段裁出 10–12s 纯净人声 | **最好**，音色就是用户想要的那个 |
| 儿童语料 | `build_child_ref.py --speaker <id>` 从 speechocean762（6–12 岁，Apache-2.0）拼紧凑参考音 | 次好；童声真实但需挑 speaker |
| 成人变调 | 用成人音色 `asetrate` 变调 | 保底，音色偏"电子童声" |

裁参考音时的检查项：
- 长度 **≤ 12s**（原因见 §8）；
- 内部**不要有长静音**（否则克隆会继承停顿）；
- 语速接近目标（参考音语速直接决定输出语速）；
- 想读对的音素要**出现在参考音里**（见 §8 的 "meow" 坑）。

## 6. 流水线（7 步）

```bash
cd <repo>/kid-english/_env/tts

# ① 抽台词
python3 scripts/lines.py --out /tmp/lines.json

# ② 合成一个候选（例：F5 克隆 + 语速 0.90 + 时长自适应）
./f5-venv/bin/python scripts/synth_f5.py \
    --ref ref/clone/ref_ant.wav --ref-txt ref/clone/ref_ant.txt \
    --out out/f5/<候选名> --speed 0.90 --fit --retries 4
#   单镜重录：加 --only 04（不重跑全片）

# ③ 回听校验（词级比对，查漏读/读错）
<repo>/kid-english/_env/.venv/bin/python scripts/asr_check.py --dir out/f5/<候选名>

# ④ 出试听 mp4 + 对比页（带中英文字卡，方便非技术用户试听）
python3 scripts/make_demo.py --dir out/f5/<候选名> --title "F5 语速0.90" --out out/demo/f5_ant_slow.mp4
python3 scripts/make_compare_page.py     # 扫描 out/demo/*.mp4 → out/demo/index.html

# ⑤ 给用户试听，等确认（检查点 C7）

# ⑥ 套回成片（拷 wav 到 <T>/voice/ 并重跑 build_video.py；<T> = <分类>/tmp/pageNNN）
zsh scripts/apply_voice.sh out/f5/<候选名>

# ⑦ 成片回听 + 时长校验 + 归档
```

**为什么必须有 ASR 回听**：TTS 的失败模式不是"难听"，而是**漏读/读错词**
（例："The"→"A"、"and"→"in"、"They"→"It"、cat→cap、four→4）。肉耳听中英混排时容易放过，
词级 ASR 比对能一次性揪出来。**只信 ASR 结果 + 人工复核差异项**，两者不一致时以人工复核为准。

## 7. 验收标准

- [ ] 每句 `wav + 0.5 ≤ 该镜目标时长`；成片总时长 = 目标时长（不超上限）
- [ ] ASR 逐句回听全句可懂（本项目基线：18/18）；差异项人工复核
- [ ] 无削波：`volumedetect` 的 `mean_volume` ≈ -20dB、`max_volume` 不低于 -2dB
- [ ] 人声压在 BGM 之上（BGM 增益约 0.16）
- [ ] 成片音轨**逐句**再听一遍（不是只抽查开头）——套回成片后可能被混音/裁剪改变

## 8. 踩坑（TTS 专有）

### 8.1 F5 参考音超过 12s → 整句被"续写"
**现象**：参考音 12s+ 时 F5 会截断参考音频但沿用完整 `ref_text`，于是把参考音**末句续写进每一句开头**
（实测整片每句都变成 "I see open water. …"，总时长 57s → 60.8s）。
**修复**：参考音严格 ≤ 12s；裁完用 `asr_check.py` 只跑一句确认无泄漏。

### 8.2 特殊音素读错（"meow" → "mio"）
**现象**：参考音里没有 /aʊ/ 时，"meow" 15 次尝试（6 种子 × 语速 0.85/0.90/0.95）全读成 "mio"。
**修复**：让参考音**含目标音素**（sound / around / water 等）；但含 /aʊ/ 的参考音整体克隆会不稳定。
**最终做法**：全片用 11.87s 无泄漏参考音，**只把那一句**用含 /aʊ/ 的参考音单独 `--only 04` 合成。
**通用原则**：个别词读错 → 换参考音**只重录那一句**，不要为一句词牺牲全片音色。

### 8.3 用低龄童声参考音会把语速拖慢
小小孩（6/7 岁）参考音语速慢，输出容易超时；需要 `--speed 1.06~1.08` 才压得进 60s。
反过来，想放慢语速用 `--speed 0.90`（本项目最终值），0.85 约 57.7s 仍在 60s 内。

### 8.4 Kokoro 音色数组维度
`np.load(voices_path)` 后必须 reshape 成 `(510, 1, 256)`，否则报 `Invalid rank for input: style`。

### 8.5 XTTS 输出长度随机波动
采样随机 → 早期版本 63–74s 超标。用 `--fit --retries` 挑最短；`--squeeze 0.30` 压缩内部长停顿。

### 8.6 ffmpeg 没有 libass / drawtext / rubberband
字幕用 PIL 渲透明 PNG 再 overlay；变调只能 `asetrate=sr*r, aresample=sr, atempo=1/r`。

## 9. 批量生产：并行、回听、续跑

一页 13–15 句、一次十几页的实测节奏（本机 MPS、`--fit --retries 2`）：
**单进程 ≈ 44 s/句；3 进程并行 ≈ 1.1 min/句/进程（≈2.4 倍吞吐）**。
MPS 是共享资源，开到 3–4 路就够，再往上单句延迟涨得比吞吐快（同 `pitfalls.md` #28 的结论）。
并行 = 对**不相交的页**各起一个 `run_stage.sh`（每个进程内部串行）。

```bash
# 批量 G5（字幕 → 配乐 → 配音 → 合成）；可多页
bash scripts/run_stage.sh --stage g5 --tts-retries 2 --pages page049 page050
```

- **`--tts-retries N`**（默认 4）= 每句换种子重试次数，`--fit` 取 N 次里**最短**的一次。
  N 大 → 更贴镜长；N 小 → 更快、更多句子超出镜长。**字幕跟随配音后（`build_video.sub_windows`），
  轻微超出只是把镜头顺延**：实测 15 页最大顺延 0–1.01 s、成片 57–59.5 s，观感可接受，所以批量用 2 合算。
- **真正长的句子**（如 7 s 塞进 5 s 镜）任何种子都塞不下 → 镜头被拉长、旁白压到下一镜。
  要不要拆句/重录看用户取舍；本系列选择"接受顺延"，不为此牺牲工期。

### 9.1 逐句回听：查漏词 + 查句首泄漏
`asr_check.py` 只查漏词，**查不出句首多出来的词**（F5 续写参考末句、幻觉开头词）。回听要带词级时间戳：

- 判据：`hyp` 出现**目标台词之外的词**（≥2 个），或**目标首词起点 > 0.25 s** → 句首有多余内容。
- 剪法：用词级时间戳定位目标首词起点，把 `t - 0.06` 之前全剪（留一点起音），原文件存 `.bak`。
  实测 `I need a new way. Bananas are…` 5.31 s → 3.41 s；`Wait, they're usually…` 6.90 s → 5.08 s。
- **即使参考音 ≤ 12 s 也会偶发**（11.87 s 参考音、`--retries 4` 的 15 句里中 1 句），所以逐句查，
  别以为"参考音没超 12 s 就安全"。

### 9.2 ASR 同音误判 ≠ 音频错
whisper 对**同音词**常误判：page060 整页主题词 `pear` 一律听成 `pier/pure/peers`，`golden` → `gold and`，
`they're` → `they are`。判据：`hyp` 与 `ref` **只有同音词差异、句子结构一致** → 音频大概率是对的。
先看是不是**整页同一个词都在"错"**，是就放过（本项目做法：报告给用户，用户听着别扭再重录）。
反例（真错，要重录）：`A pear is a kind of…` 被连读成 `appear as a kind of…` —— 这是**结构**变了，不是同音。

### 9.3 断点续跑：别从头重录
`synth_f5.py` **不做幂等**：重跑会把整页每句都重录一遍（`run_stage.sh` 的"跳过已存在产物"不含 TTS）。
中断/重启后只补缺的句子：

```bash
# 只补 out/f5/<页>_ant_slow/ 里缺的那几句（--only 接镜号，逗号分隔）
tts/f5-venv/bin/python scripts/synth_f5.py --brief <W>/brief.json \
    --ref ref/clone/ref_ant.wav --ref-txt ref/clone/ref_ant.txt \
    --out out/f5/<页>_ant_slow --speed 0.90 --fit --retries 2 --only 15,18
```

每句 wav **边合成边落盘**，所以"缺哪句补哪句"是安全的；补完照常 `cp` 到 `<T>/voice/`，再 `build_video.py`。
**辅助脚本别放 `/tmp`**：macOS 重启会清空 `/tmp`，本轮批量因此白丢过一次续跑脚本。

## 10. 归档与交付约定

配音相关的**全部资产**（脚本、参考音、候选、试听、对比页、依赖快照）集中放 `<repo>/kid-english/_env/tts/`，
项目目录只保留**最终采用的那一份** `<T>/voice/shotNN.wav`（产物，在 tmp 根下）。这样下次换音色不用翻项目目录。

- `tts/.gitignore` 排除 `/models/` `/data/` `/*-venv/` `*.aiff` `*.m4a`；仓库根 `.gitignore` 排除 `*.mp4` 等
  （**约定：只存文档与可复用脚本，不存素材/成品/测试产物**）。
- 试听 mp4 与 poster jpg 体积小、可入库；成片 mp4 不入库。
- **试听 mp4 必须 `-movflags +faststart`**（`moov` 写在文件头）。否则浏览器要下完整个文件才能拿到索引，
  未播放时是长时间黑屏。
- **对比页每个 `<video>` 都要给 `poster`**（首帧导出的 jpg）。默认 `preload="metadata"` 时浏览器不解码首帧，
  没有 poster 就是一块黑框——用户会以为视频坏了（见 `pitfalls.md` #16）。
- 归档时把 `README.md`（环境/模型/脚本/坑）和 `MANIFEST.md`（资产清单与体积）一起写上，
  否则半年后没人知道这些权重和 venv 是怎么装的。
- 许可要在 README 里写清：XTTS v2 = CPML 非商用；Kokoro = Apache-2.0；
  **参考音若来自用户提供的素材，商用前需确认原声授权**。