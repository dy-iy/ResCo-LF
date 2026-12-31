# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2254 | 325 |
| LF 覆盖 | 11218 → 10386 | 1616 → 1525 |
| LF 新增 / 丢失覆盖 | 124 / 956 | 23 / 114 |
| 聚合输出 | 11218 → 10386 | 1616 → 1525 |
| 新增 / 丢失输出 | 124 / 956 | 23 / 114 |
| 预测变化样本 | 1382 | 188 |
| 类别翻转 | 302 | 51 |
| 投票未变但聚合预测变化 | 78 | 10 |
| LF 冲突 | 537 → 300 | 75 → 36 |
| 概率变化样本 | 8714 | 1263 |
| 最大概率差的均值 | 0.037184 | 0.040833 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.20% | 79.73% |
| 全量 Macro-F1 | 73.49% | 78.91% |

验证集：修复 60 · 退化 87 · 新增误标 14


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 288 | 37 |
| lf_pos_lexicon_net | 1627 | 230 |
| lf_neg_verdict_tail_lex | 481 | 83 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bc2d237eec555dafa99cf390136b70f5ba88429a3449dc1c0ccc67bacea675f4 | c83529f64f355bf21d3422b7ccf23f9c7ee89f18eebd180753e54f56c4acc9ad |
| results/lf_votes.csv | 2bfb2d3801ecb3f991dc4671fcda79fdfc4adf9300221fb731a1b169668c4010 | 05284f2a7ceae7b33e336308e34c44289c4b5b238e2ba984a9fcc8e045e49fd6 |
| Snorkel/weak_labels.csv | df00f94feea39055fb7d9430bc185aa092154a0e1a5c8adf09fc143a5ed020a5 | f7cf8ad8dc4c6af42c300512a5b64f853c92e2475e674f5b7147238113b44e47 |

</details>
