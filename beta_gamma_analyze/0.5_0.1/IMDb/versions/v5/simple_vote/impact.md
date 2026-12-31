# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 12929 | 1616 |
| LF 覆盖 | 14643 → 16591 | 1830 → 2067 |
| LF 新增 / 丢失覆盖 | 1954 / 6 | 238 / 1 |
| 聚合输出 | 14077 → 15766 | 1753 → 1965 |
| 新增 / 丢失输出 | 2290 / 601 | 285 / 73 |
| 预测变化样本 | 2908 | 359 |
| 类别翻转 | 17 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1249 → 2307 | 167 → 292 |
| 概率变化样本 | 3915 | 485 |
| 最大概率差的均值 | 0.074853 | 0.072221 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 61.92% | 67.40% |
| 全量 Macro-F1 | 72.80% | 75.25% |

验证集：修复 195 · 退化 58 · 新增误标 91


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_verdict_phrase | 234 | 24 |
| lf_neg_defect_balance | 3236 | 448 |
| lf_neg_avoid_waste_pattern | 698 | 97 |
| lf_pos_craft_balance | 9238 | 1122 |
| lf_neg_firstperson_tail_balance | 2386 | 333 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 3bbc07411ce8c277daaafb82d3745f8936fd3ad8f30bd4b0d014ab70818e3ded | d5f8e278f0ba91933924ebf1eb767a18e55dcdcdc1ce17503019b5352df14767 |
| results/lf_votes.csv | d522eb95e8302476d101866facd329f350a0d7a8f48ccd2253bec391f3cdbfd9 | 22f64df2c8f6494a194854e4a33e51e5eeb432bc9a01b42a7576d98ae39a990b |
| simple_vote/weak_labels.csv | 78e7c12c813271fac2b24c6ea08c95d9d7122cf6778816fb2b26b177b6231fba | a0f5fc9c72eb6f59b33b3e8fcfac34846d1ae6966b4855edf88503c3984c241a |

</details>
