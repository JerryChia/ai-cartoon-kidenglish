# 豆包工作账号切换 · 完整上下文交接文档

> 生成时间：2026-10-19（UTC+8）
> 用途：切换豆包工作账号前，完整记录本项目所有聊天内容、产物路径、硬约束与待办，供新账号/后续会话恢复上下文。
> 项目名：ai-cartoon（Project ID 38435454680284418，用户角色 owner）

---

## 0. 一句话项目概述

**102 页儿童科普思维导图 PDF → 每页一部英语启蒙 AI 视频剧本**的批量生产与质量闭环项目（**只负责生成剧本并审查连贯性，不负责生成视频**）；随后延伸出抖音发布运营线（合集封面、账号头像、发布标签、总览看板嵌入）。

---

## 1. 项目定位与工作目录

| 项 | 值 |
|---|---|
| 工作根目录 | `/Users/jiayazhou/Documents/ai-cartoon/english/KidsEnglishAIVideos/`（含 ref/、pages/、skills/、.creative-design/、doubao/） |
| Git 仓库根 | `/Users/jiayazhou/Documents/ai-cartoon`（`.git` 在此；远端 `<内部 git 仓库>`，分支 main） |
| Git 注意 | 根目录 `.git/info/exclude` 默认忽略大部分文件，须 `git add -f` 强制添加 |
| 主项目（默认输出目录） | `/Users/jiayazhou/DoubaoWork/chats/2026-10-13/new-chat` |
| 企业信息 | 海信集团 / 系统软件开发所 / 贾亚洲（jiayazhou@hisense.com） |
| Canvas Workspace | `cws_58787959769936898`（本环境无 design-cli，画布写入分支无法执行，仅走交付分支） |

---

## 2. 长期锁定口径（原文级硬约束，长期有效，不得更改）

- **总时长**：57 秒左右（60 秒内）
- **分镜数量**：自己看着来（实际 18 镜，约 3 秒/镜）
- **风格**：2D 吉卜力手绘动画
- **比例**：16:9
- **字幕**：底部中英双语——英文在上（白色粗体、黑色描边）、中文在下（白色常规体）
- **职责边界**：只生成剧本并审查连贯性，**不负责生成视频**
- **Git 指示**："先修改，先不提交到 git，后面统一提交"（长期有效，至今未 commit）
- **知识点来源**：100% 取自 `pages/pages_data.json` 的 raw_text，字幕英文直接采用原文或最小拆句，**禁止虚构**

---

## 3. 方法论（已固化进 Skill：video-style-replicator）

**Skill 双副本同步（重要！）**：系统实际加载 `.user_skills` 副本；修改项目内 `english/KidsEnglishAIVideos/skills/video-style-replicator/SKILL.md` 后**必须 cp 同步到** `/Users/jiayazhou/Library/Application Support/DoubaoWork/Default/.doubaowork/agent_mode/workspace/.user_skills/video-style-replicator/SKILL.md` 并 diff 校验，否则用户会"找不到"经验。当前两份已 diff 一致。

**连贯性方法论（用户原文，已固化）**：
1. **剧情节拍拆解**：不要逐句切镜头。先锚定核心叙事节点（日常铺垫快速带过，关键冲突、情绪反转、悬念结尾单独规划镜头）；一句话一个节拍，节拍数 = 镜头数。
2. **分镜四要素检测**：每格分镜必须含——**主体**（固定外观、材质、比例，避免只写"一个女孩"）、**动作**（从哪里开始、中间发生什么、停在哪里，避免只写"向前走"）、**镜头**（景别、机位、运镜和时长）、**衔接**（上一镜结束的姿态和位置 = 下一镜的起点）。
3. **视觉流与动作衔接**：上一镜角色看向右边，下一镜关键信息应在右边；上一镜动作向左，下一镜运动方向接住。利用**"动势见机"**原则，在动作即将发生的瞬间截断，作为下一段的起始帧。

**每页产物固定结构**（script.md）：18 节拍故事线 → S01–S18 四要素分镜 → 连贯性检测报告 → AI 生成提示词 → 技术参数表（seedance_2.5，16:9）。

---

## 4. 已完成交付清单（102 页剧本主线）

### 4.1 剧本批生产（全部完成并交付）
- **102 页全部生成**，落盘 `pages/pageXXX/script.md` + 源图 `pageXXX.png`
- **p005 重写**（青蛙）：用户要求"重新出 page005，要和 page025 一起看、有递进关系"→ 18 镜、14/14 知识点覆盖、S17 悬念钩子"青蛙从哪里来"直指 p025 生命周期、角色/场景与 p025 一致
- **分组硬约束**：①青蛙 p005+p025（递进）②蝴蝶 p032+p033+p034（同一角色场景配色连续）
- **p031–p102 终审**（用户要求"最后再审查 page031-page102，看剧本内容是否连贯、是否冲突"）：委派 OrganizeAgent 分片并行审查，修复 6 页 8 项：
  - p034 蝴蝶组毛虫配色跨页不一致 → 对齐 p032 基准
  - p044 S11 字幕重复 → 删重
  - p088/p090 "building buildings" 生硬 → 改用 raw 原句收尾
  - p100 漏 3 个部件标签、p101 漏 2 个 → 补入并同步节拍/提示词
  - 另留 **22 条观察项**未擅自改（见 7.2），审查报告：`pages/_review/review_report.md`

### 4.2 分类统计（已交付）
- 用户问"前面动物、中间水果、后面工程车，你看有几类"→ 用脚本统计 pages_data.json 的 topic_group：**28 个原始分类，归纳 4 大类 = 动物 46 页（19 子类）/ 水果 26 页 / 蔬菜 10 页 / 车辆 20 页（7 子类：特种车 3、工程车 6、城市服务车 3、生活服务车 1、公共交通 3、汽车构造 3、航空器 1）**
- 交付：文字结论 + ECharts sunburst（三层：102页 → 4大类 → 细分）

### 4.3 水果类剧本范式讲解（已交付）
- 用户问"水果类剧本是什么类型，看 page047 详细解释"→ 结论：**生活认知型叙事**（感官体验链：形状→颜色→口感→生活常识→受欢迎），18 节拍四段式（铺垫·外形 S01–04 / 高潮·颜色口感 S05–10 / 冲突·烂香蕉 S11–13 / 收尾·受欢迎+夕阳 S14–18），情绪曲线低谷在 S11–S12（单独立镜 4 秒/镜），与动物类（习性探索）、车辆类（功能认知）三维对比 + ECharts 情绪曲线图

### 4.4 兔子妈妈视频对比 + 互动钩子改造（已交付）
- 用户上传抖音视频《陪娃学英语_我更喜欢香蕉》（1920×1080，18.8s，本地 `/Users/jiayazhou/Documents/ai-cartoon/downloads/douyin/`）：3D 卡通亲子问答视频——兔妈妈（红上衣绿围裙）+兔宝宝（绿衣黄背带）客厅场景，问答循环（Look! What do you see? → What color is it? → Do you like apples? → No, I don't）
- 对比交付：两种剧本结构对比表 + 双轨结构对比图（HTML/SVG）
- 用户"智能二选一"→ **选了旁白型（原剧本）**为唯一主线：知识密度（每页 14 知识点，对话型装不下）、AI 生成可控性（对话型口型/双角色易翻车）、102 页流水线已跑通；零成本吸收互动优势 → **每页结尾加提问式互动钩子字幕**
- 技术改造：**102/102 页就地修改**，三处同步（节拍第 18 条 + 结尾分镜 S18 字幕 + AI 提示词"结尾："段）逐字一致；类型 = 替换型 95 页 + 追加型 7 页（p001/p002/p003/p025/p034/p058/p065）；提问句按 What/Can/Where/How many/Who/Do you like 错开；样例 p005=Can you guess where a frog comes from? / p047=Do you like bananas? / p092=Who takes away our garbage?
- 变更报告：`pages/_review/ending_hooks_report.md`

---

## 5. 抖音运营产出线

### 5.1 动物合集发布装（p001–p046）
- **合集名**：《动物乐园英语课》；副标钩子"46 个动物 一集一个"（后被用户改为封面"共46集"，正文文案口径是否同步未确认）
- **一句话介绍**（已定稿）：《动物乐园英语课》46集2D吉卜力手绘儿童英语启蒙动画，中英双语字幕、每集约57秒，3-8岁孩子每天3分钟轻松开口说英语！
- **封面三规格**（2D 吉卜力动物大聚会群像）：
  - 9:16 竖版：v1 首版（副标误渲染"46个动物一课一个"）→ v2 文字修正"共46集" = `https://aka.doubaocdn.com/s/VLu2I21iCC`
  - 16:9 横版（与 page 内容素材宽高一致）v3 = `https://aka.doubaocdn.com/s/0kxVGvNtxv`
  - 1:1 方版 v4 = `https://aka.doubaocdn.com/s/piDJUEFigL`；v5 文字改版（"英语启蒙动画"+"动物篇"）= `https://aka.doubaocdn.com/s/oFJlWi7pVj`；v6 第二行"动物篇 @一颗大鸭梨" = `https://aka.doubaocdn.com/s/EJuI5w43Iv`
- **方案记录**：`.creative-design/douyin-animal-collection-cover/brief.md`（含全部版本与文字核验）
- **已知限制**：单张生图只覆盖十余种动物（大象/狮子/老虎/熊猫/长颈鹿/骆驼/河马/猴子/兔子/鲸鱼/章鱼/海龟/青蛙/火烈鸟等），**未覆盖全部 43 物种**；如需全量可分层生成+拼接（用户未拍板）

### 5.2 账号头像（抖音号"一颗大鸭梨"，孩子手绘梨画动漫化）
- 原图：`/Users/jiayazhou/Downloads/微信图片_20261017185636_906_3.jpg`（孩子手绘：两个梨 + 粉色底 + 蓝橙线条 + 左上竖排"秋梨"）
- v1 动漫版（秋梨字）= `https://aka.doubaocdn.com/s/84d2Hg5FvC`
- v2a 带字"鸭梨" = `https://aka.doubaocdn.com/s/0HINwrA3d5`；v2b 无字版 = `https://aka.doubaocdn.com/s/UyzjANDyjB`
- v3 手绘感保留版（用户反馈"太完整了，要保留手绘的不完整感"→ 基于原图轻度润色）= `https://aka.doubaocdn.com/s/GJ3siyGDhN`
- **方案记录**：`.creative-design/douyin-avatar-pear/brief.md`

### 5.3 抖音发布标签（102 页逐页直接复制版）
- **文件**：`pages/douyin_tags.md`（每页一行完整标签串，按系列分节：动物 46 / 水果 26 / 蔬菜 10 / 交通工具 20）
- **方法论**（用户提供原文）：精准 + 增量 + 场景全覆盖；不堆砌无关热点；统一账号用词（固定 #磨耳朵 而非同义混用）；发布 1-2 小时数据低迷可删重发、替换 1 个拓展标签测试；长期沉淀"高流量标签池"，淘汰 30 天无互动标签
- **标签结构**（每行 6 个）：`#英语启蒙动画 + #当集英文物品标签 + #儿童英语听力 + #系列主题标签 + #亲子早教 + #磨耳朵`
  - 系列主题标签：#趣味动物英语 / #趣味水果英语 / #趣味蔬菜英语 / #趣味交通工具英语
  - 英文物品标签示例：#Cat #Flamingo #Banana #Broccoli #FireTruck（**为何用英文**已向用户解释：精准匹配英语启蒙内容人群，避免与中文大词互相稀释；中文词留给通用池和场景扩展，如 #海洋动物 #健康饮食 #工程车）
- **看板嵌入**：`pages/index.html`"总览 · 全部成片"每张视频卡片 video 下方显示该页标签（新增 `pages/tags.js` 102 键数据文件 + `.vtags` 样式 + 渲染行），已验证语法 OK

---

## 6. 关键 ID / 数据索引

- **数据源**：`pages/pages_data.json`（102 条；page 字段为 int：p001=idx0 … p102=idx101；含 page/cn_animal/en_animal/topic_group/raw_text）
- **源图**：`ref/pdf_pages/p001.png–p102.png`；规划数据：`ref/pdf_pages/index.json`、`topics.md`、`series_plan.md`、`groups.json`
- **每页产物**：`pages/pageXXX/script.md`（典型样本：page005 动物最新版 / page047 水果 / page092 车辆 / page082 蔬菜）
- **审查报告**：`pages/_review/review_report.md`（72 页审查明细 + 22 观察项）
- **结束钩子总表**：`pages/_review/ending_hooks_report.md`
- **Skill**：`english/KidsEnglishAIVideos/skills/video-style-replicator/SKILL.md` ↔ 同步副本 `.user_skills/video-style-replicator/SKILL.md`
- **参考视频本地**：`/Users/jiayazhou/Documents/ai-cartoon/downloads/douyin/`（兔子妈妈香蕉视频等）

---

## 7. 待办 / 未决事项

1. **Git 统一提交**（用户已多次指示"先修改，先不提交，后面统一提交"）：102 页剧本、审查修复、p005 重写、结束钩子改造、封面方案、头像方案、标签文件、index.html 嵌入均未 commit；本地唯一 commit ce21c55 是否 push 未确认（发生在"先不提交"指示之前，需核验 `git ls-remote origin main`）
2. **22 条观察项待用户拍板**（review_report.md）：p052 lemon seeds / p077 shell / p080 flesh 是否补标签、p037"用爪子和爪子"文风润色等
3. **封面动物阵容补齐**：是否采用分层生成+拼接让 43 物种全量出现（未定）
4. **合集正文文案口径**：封面已改"共46集"，介绍文案是否同步（原"46个动物一集一个"句式）待确认
5. **视频生成**：剧本→成片由用户侧进行（index.html DATA 显示 G4/G5 已有 70 部成片，与当前会话无关的历史进度）

---

## 8. 本窗口最后轮次（标签/看板相关，供快速续接）

- 用户原标签写法诊断：5 个同义变体（#英语启蒙动画 #英语启蒙磨耳朵 #每日磨耳朵 #趣味英语启蒙动画 #英语启蒙动画磨耳朵）≈ 1 个词，无精准增量层、无内容词 → 对比新方案各标签职责，已向用户解释"为何用英文物种标签"
- 标签已写入 `pages/douyin_tags.md`（逐页复制版）+ 嵌入 `pages/index.html` 总览卡片 + `pages/tags.js`
- 下一会话可直接续做的事：git 统一提交、观察项拍板、封面/头像后续微调、标签方案按数据反馈迭代
