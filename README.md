# 造乐山河 · 八键山水琴

![整机效果](docs/img/shanhe/01-whole.jpg)

弹一个音，升起一处风景。八个琴键对应八处山水景物：按键力度决定景物升起多高，连续弹奏带着小船沿河道前行，演奏中天光从暖色渐变成月夜。本仓库是「音乐可视化放松」项目的第二版，含浏览器 3D 互动演示、八张效果图、演示视频/音频、制作源文件与 30 小时学生项目方案；第一版「心弦」网页钢琴仍在下方。

**在线弹：<https://cdh66666.github.io/xinxian-relax-piano/shanhe/>**（电脑/手机浏览器直接打开，无需安装）

| 项目 | 说明 |
|---|---|
| 八键八景 | 1 Do 青丘 · 2 Re 飞瀑 · 3 Mi 叠峰 · 4 Fa 松林 · 5 Sol 古亭 · 6 La 石桥 · 7 Si 高岭 · 1′ 远山 |
| 力度两档 | 轻按升起约 8 mm，重按约 18 mm（设计值，实物需逐键校准） |
| 节奏行船 | 连续按键带小船在河道往返，弹得快船走得快，到端点自动折返 |
| 日夜灯光 | 暖色天光渐转蓝，月亮与亭灯亮起，瀑布泛流光 |
| 演示 | three.js 实时 3D，可拖动旋转、Ctrl+滚轮缩放；附 16 秒演示视频与演奏音频 |
| 课程 | 30 小时工程课（15 次 × 2 小时），适合初高中学生 |
| 状态 | 概念演示：效果图 + 网页模型；未含加工图、控制板固件与样机实测 |

<table>
<tr>
<td><img src="docs/img/shanhe/02-keymap.jpg"><br>八键对应八景，从左到右依次升起</td>
<td><img src="docs/img/shanhe/03-top.jpg"><br>俯视布局：琴键、河道与八组景物</td>
</tr>
<tr>
<td><img src="docs/img/shanhe/04-light.jpg"><br>轻按古亭：升起约 8 mm</td>
<td><img src="docs/img/shanhe/05-heavy.jpg"><br>重按同一琴键：升起约 18 mm</td>
</tr>
<tr>
<td><img src="docs/img/shanhe/06-boat-left.jpg"><br>小船行至左端，到端点自动折返</td>
<td><img src="docs/img/shanhe/07-boat-right.jpg"><br>行至右端折返，船速随弹奏快慢变化</td>
</tr>
<tr>
<td><img src="docs/img/shanhe/08-night.jpg"><br>夜景：月亮与亭灯亮起</td>
<td><img src="docs/img/shanhe/01-whole.jpg"><br>整机：左侧扬声器，右侧音量旋钮</td>
</tr>
</table>

## 玩法

- 网页里点琴键，或按键盘 **A S D F G H J K**；按住 **Shift** 或点「重按」模拟力度。
- 按住琴键看景物升起，松手落下；连续按键让小船前进，快速连弹船走得更快。
- 拖动旋转视角，Ctrl + 滚轮缩放，双击复位。

## 快速开始

- 在线：打开 <https://cdh66666.github.io/xinxian-relax-piano/shanhe/>，点琴键或按 A S D F G H J K。
- 本地：在本目录运行 `python -m http.server 8000`，浏览器打开 `http://localhost:8000/shanhe/`（3D 页面需要 http 服务，不能直接双击）。
- v1 心弦：双击根目录 `index.html` 即可弹。

## 版本演进

- **v2 造乐山河 · 八键山水琴**（2026-12）：实体装置概念版——八键八景、力度升降、节奏行船、日夜灯光。本仓库新增 8 张效果图、3D 网页演示、演示视频/音频、方案页与 Blender 制作源文件。
- **v1 心弦**（2026-12）：浏览器即弹的音乐可视化放松钢琴，带呼吸引导与前后紧张度记录。在线玩：<https://cdh66666.github.io/xinxian-relax-piano/>，学生研究方案与论文见下。

## 目录

- `shanhe/`：3D 互动演示（three.js）、演示视频 `demo.mp4`、演奏音频 `demo-audio.wav`、方案页 1–2。
- `docs/img/shanhe/`：八张高清效果图。
- `source/`：制作源文件——Blender 场景脚本、排版与网页生成脚本、琴键数据 `keys.json`。
- `index.html`：v1「心弦」网页钢琴，单文件，可直接双击打开。
- `docs/img/`：v1 截图。

## 制作源文件说明

- 只从 `piano.py` 进入三维场景，其余场景脚本提供基础函数和布局片段；原环境为 Blender 5.1、NVIDIA OptiX。
- 以 `source/` 为工作目录，`blender -b -P piano.py -- sample` 生成效果图及模型数据，去掉 `-- sample` 生成动画帧。
- `film.py` 使用 Python、numpy、Pillow、imageio-ffmpeg 合成视频和配乐。
- `keys.json` 依次记录起音秒数、从零计的键号及力度档位；`parentweb.py` + `keypack.py` 生成独立互动页（需 PyMuPDF）。
- 网页版 `shanhe/index.html` 已把 `preview/piano` 的资源改为同目录引用，可直接静态托管。

完整家长版方案（含课程大纲）由工作室另行提供。

---

## 第一版：心弦 · 音乐可视化放松钢琴

![演奏画面](docs/img/play.jpg)

一个打开网页就能弹的放松小工具：按键弹琴，音符化成上升的光带和粒子；可开 6 次/分钟的呼吸引导；前后各打一次“紧张度”分，自动记在本机，方便做小实验。

**在线试用：https://cdh66666.github.io/xinxian-relax-piano/**

| 项目 | 说明 |
|---|---|
| 运行环境 | 任意浏览器（电脑 / 手机 / 平板），无需安装 |
| 输入 | 电脑键盘 A–; 与 Q–P、鼠标/触屏、MIDI 键盘 |
| 音阶 | 五声音阶（怎么弹都和谐，默认）/ 大调 / 全部半音 |
| 放松设计 | 柔和音色+混响、低音铺底、慢速自动演奏、呼吸引导（吸 5 秒 / 呼 5 秒） |
| 数据 | 演奏前后紧张度 1–10 分、时长，存浏览器 localStorage（键名 `xinxian`） |

<table><tr>
<td><img src="docs/img/intro.jpg"><br>开始前打分</td>
<td><img src="docs/img/done.jpg"><br>结束后打分并显示变化</td>
</tr></table>

---

## v1 学生研究方案（简化版）

**题目建议**：《基于交互式音乐可视化与呼吸引导的短时减压研究》

**一句话**：原题 HARMONI 用了 11 个 AI 模型、多模态情绪识别和 108 人随机对照实验，高中/本科阶段很难复现。这里保留它最核心、证据最充分的部分——**音乐能减压**、**慢呼吸能放松**、**先顺着情绪再慢慢引导（同步原则 Iso-principle）**——做成一个能亲手弹的可视化钢琴，再用一个小实验验证效果。

### 做什么
1. **交互**：弹奏 → 声音 + 光的同步反馈（本仓库已实现）。
2. **引导**：呼吸圈 6 次/分钟；自动演奏从稍快逐渐放慢（同步原则的简化实现）。
3. **测量**：前后主观紧张度（可换成标准量表 STAI-6 / PSS），有条件再加手环心率。

### 小实验设计（可在学校完成）
- 被试：同学 20–40 人，先做 2 分钟心算/计时任务制造轻度压力。
- 随机分 2–3 组，各 5 分钟：A 静坐；B 只听放松音乐；C 用“心弦”弹奏 + 呼吸引导。
- 指标：前后紧张度（或 STAI-6）、心率；比较三组变化量（t 检验或方差分析）。
- 可扩展：比较“有可视化 / 无可视化”，看视觉反馈是否额外有用——这正是目前文献里证据还不足的地方，适合作为学生的创新点。

### 论文支撑
1. de Witte M. 等 (2022). Music therapy for stress reduction: a systematic review and meta-analysis. *Health Psychology Review*, 16(1), 134–159. doi:10.1080/17437199.2020.1846580 —— 47 项研究、2747 人，音乐治疗对压力指标总体效应 d≈0.72（中到大）。[PubMed](https://pubmed.ncbi.nlm.nih.gov/33176590/)
2. de Witte M. 等 (2020). Effects of music interventions on stress-related outcomes: a systematic review and two meta-analyses. *Health Psychology Review*. —— 104 项随机对照试验，音乐干预对生理和心理压力指标都有效。[PubMed](https://pubmed.ncbi.nlm.nih.gov/31167611/)
3. Thoma M. V. 等 (2013). The effect of music on the human stress response. *PLoS ONE*, 8(8), e70156. —— 压力任务前听放松音乐，自主神经系统恢复更快。[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3734071)
4. Starcke K., Mayr J., von Georgi R. (2021). Emotion Modulation through Music after Sadness Induction—The Iso Principle in a Controlled Experimental Study. *IJERPH*, 18(23), 12486. —— 同步原则的对照实验证据：音乐情绪的先后顺序会影响最终情绪。[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8656869)
5. Zaccaro A. 等 (2018). How Breath-Control Can Change Your Life: A Systematic Review on Psycho-Physiological Correlates of Slow Breathing. *Frontiers in Human Neuroscience*, 12, 353. —— 每分钟少于 10 次的慢呼吸提升心率变异性，带来放松、降低焦虑。[PubMed](https://pubmed.ncbi.nlm.nih.gov/30245619/)
6. Bittman B. 等 (2005). Recreational music-making modulates the human stress response: a preliminary individualized gene expression strategy. *Medical Science Monitor*. —— 不会乐器的人参加键盘弹奏课后压力相关基因表达出现逆转（小样本、受乐器厂商资助，作为“自己弹也能减压”的初步证据）。[PubMed](https://pubmed.ncbi.nlm.nih.gov/15668624/)
7. MIT Media Lab (2023, CHI). Investigating the physiological and psychological effect of an interactive musical interface for stress and anxiety reduction. —— 交互式、可个性化的音乐界面能有效降低压力。[项目页](https://www.media.mit.edu/publications/investigating-the-physiological-and-psychological-effect-of-an-interactive-musical-interface-for-stress-and-anxiety-reduction)

> 说明：音乐 + 视觉（视听联合）减压的研究多为小样本，结论尚不一致；“可视化是否带来额外效果”可以作为学生实验要回答的问题，而不是已有结论。
