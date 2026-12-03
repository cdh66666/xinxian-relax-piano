# 心弦 · 音乐可视化放松钢琴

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

## 给学生的项目方案（简化版）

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

## 目录
- `index.html`：全部代码（Web Audio 合成音色 + Canvas 粒子光效），单文件，可直接双击打开。
- `docs/img/`：截图。
