# β × γ 热力图选版

运行[绘图脚本](draw.py)生成八版总览和各版图表。版本 A–H 对应合集 `heatmaps.pdf` 的第 1–8 页，页内只有论文插图。压缩包 `heatmaps.zip` 另含每版独立的矢量 PDF、SVG 和 600 dpi PNG，以及 A 版的单栏竖排文件 `A_one_column`。横坐标 β 从左到右为 0.125、0.25、0.50，纵坐标 γ 从上到下为 0.025、0.05、0.10。

## 怎么选

| 版式 | 推荐用途 | 读图提示 |
| --- | --- | --- |
| A · 单色方格 | 论文附录首选，灰度打印也能辨认 | 细白线分格，图题在上方。蓝色越深，分数越高 |
| B · 黄绿蓝方格 | 希望一眼看清高分位置 | 浅黄到深蓝，方格连续，图题在下方 |
| C · 紫红至浅桃 | 跨双栏放图且纵向空间有限 | 低分深紫，高分浅桃，色阶方向与 A 不同 |
| D · 红黄绿矩阵 | 彩色展示时对照两端 | 红低绿高。红绿色觉差异和灰度打印会降低可辨性 |
| E · 青橙圆角格 | 正文紧凑排版、组会汇报 | 左青右橙，共享 γ 刻度。β 在上方，两条色标在下方 |
| F · 等径圆点 | 报告投影、减少实色覆盖面积 | 点径固定，只用颜色编码分数 |
| G · 对角双值格 | 逐个参数组合同时比较两项指标 | 每格左上为域内，右下为迁移。两部分分别映射到各自色条 |
| H · 相对默认值的变化 | 讨论相同参数变化下两类任务的降幅 | 新配置减默认配置，单位为百分点。两图共用同一个线性色标 |

**读图约定**　黑框标记预设配置 β = 0.25、γ = 0.05。A–G 的粗体标记每项指标的最高分，域内为 80.30%，迁移为 71.15%。A–G 分别使用域内 77–81、迁移 60–72 的色标，深浅只宜在同一指标内比较。需要直接比较变化幅度时选 H，白色附近对应零变化。H 根据未舍入的分数相减，最后保留两位小数。

## 与论文原图的对应关系

以下四版借鉴论文中的视觉做法，数据都来自本项目。E–H 为适应这组 3 × 3 结果另作的设计。

- A 参考 Zhang 等人在 [Findings of EMNLP 2025 的图 4](https://aclanthology.org/2025.findings-emnlp.1316.pdf#page=8) 中使用的蓝色分级、格内 F1 数值及窄竖向色条。
- B 参考 [DMHM，ACL 2026 图 4](https://aclanthology.org/2026.acl-long.180.pdf#page=21) 的黄绿蓝方格和双参数坐标，另加两位小数及默认框。
- C 参考 Campos 等人在 [COLING 2020 图 2](https://aclanthology.org/2020.coling-main.230.pdf#page=7) 中并排展示的超参数热力图。保留高值更亮的方向、窄色条和下方图题。
- D 参考 Zhao 等人在 [ICML 2023 图 2](https://proceedings.mlr.press/v202/zhao23d/zhao23d.pdf#page=4) 中使用的红黄绿配色、紧凑双图和格内注数。

## 图注与插图

适用于 A–F 的英文图注

> Sensitivity of ResCo-LF to β and γ. Each cell reports the mean test Macro-F1 (%) of the downstream logistic regression classifier across (a) ten in-domain datasets and (b) ten transfer directions. Black outlines mark the default setting (β = 0.25, γ = 0.05). Bold values indicate the highest mean in each panel. The panels use separate color scales.

适用于 H 的英文图注

> Change in mean test Macro-F1 relative to the default setting (β = 0.25, γ = 0.05). Values are in percentage points. Both panels use the same color scale.

如果使用合集，把文件放入 LaTeX 项目的 figures 目录。示例使用 A 版，修改 page 数字即可换图。

```latex
\begin{figure*}[t]
  \centering
  \includegraphics[page=1,width=\textwidth]{figures/heatmaps.pdf}
  \caption{Sensitivity of ResCo-LF to $\beta$ and $\gamma$. Cells show mean test
  Macro-F1 (\%) across ten in-domain datasets and ten transfer directions.
  Black outlines mark the default setting. Bold values indicate the highest
  mean in each panel. The panels use separate color scales.}
  \label{fig:beta-gamma}
\end{figure*}
```

要排成单栏，可从压缩包取出 `pdf/A_one_column.pdf`，放入 figures 目录并使用 `\includegraphics[width=\columnwidth]{figures/A_one_column.pdf}`。

## 数据与复现

图中使用真实迭代实验的 `grid.csv`。原始脚本 `draw.py` 逐组对照 `by_case.csv` 的 180 条下游评估记录，不做插值或平滑。默认组来自历史前四轮，另 8 组每组运行一次，共享首轮候选，后续独立生成。单次结果包含模型采样波动，图中没有显著性标记。

在仓库的 `beta_gamma_analyze/heatmap_styles` 目录运行 `python -B -X utf8 draw.py` 即可重新出图。需使用安装了 reportlab 和 pypdf 的 Python、Poppler 的 pdftoppm 与 pdftocairo，以及 Windows 字体 Times New Roman、Arial、Calibri、微软雅黑。此脚本只读上一级目录中的实验记录。
