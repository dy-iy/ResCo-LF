# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 4838 | 599 |
| LF 覆盖 | 18584 → 19247 | 2369 → 2444 |
| LF 新增 / 丢失覆盖 | 697 / 34 | 77 / 2 |
| 聚合输出 | 18584 → 19247 | 2369 → 2444 |
| 新增 / 丢失输出 | 697 / 34 | 77 / 2 |
| 预测变化样本 | 905 | 106 |
| 类别翻转 | 174 | 27 |
| 投票未变但聚合预测变化 | 60 | 14 |
| LF 冲突 | 970 → 1050 | 120 → 136 |
| 概率变化样本 | 8170 | 970 |
| 最大概率差的均值 | 0.020377 | 0.019379 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.58% | 57.58% |
| 全量 Macro-F1 | 66.89% | 68.79% |

验证集：修复 85 · 退化 9 · 新增误标 19


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 84 | 10 |
| lf_neg_dismissal_pattern | 237 | 34 |
| lf_neg_value_mismatch_lexicon | 1384 | 146 |
| lf_neg_postbut_verdict_lexicon | 1481 | 159 |
| lf_pos_fresh_quality_lexicon | 2173 | 300 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 4cfd3753352fb994b7091b1652eca4706800745217e4aec8e575584e7488a7fc | 6a0ff311e09f64b6dae7e9c2751a81c92b7ba6b5d45204316a497ff60649fd97 |
| results/lf_votes.csv | 35b643a1a092d59f505b501a2d0e36124b815b87770a2d72d636a820ebdc23e3 | dc4fbbc98e72c0844da409a9a4b63c619e3e4d9177d3aa6fb9b1ddc4fac61a96 |
| Snorkel/weak_labels.csv | 0e26f0b5e303ac21281095126b5a820e62385abe0d9d7af989d65247f129745f | 6f7c9be4cb55c176a50411c11064daa0c3761a8ddb55261d253152864e042826 |

</details>
