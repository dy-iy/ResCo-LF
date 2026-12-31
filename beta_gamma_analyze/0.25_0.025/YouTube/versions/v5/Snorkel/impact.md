# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 375 | 23 |
| LF 覆盖 | 1054 → 1118 | 100 → 105 |
| LF 新增 / 丢失覆盖 | 64 / 0 | 5 / 0 |
| 聚合输出 | 1054 → 1118 | 100 → 105 |
| 新增 / 丢失输出 | 64 / 0 | 5 / 0 |
| 预测变化样本 | 68 | 5 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 26 → 26 | 1 → 1 |
| 概率变化样本 | 747 | 64 |
| 最大概率差的均值 | 0.039465 | 0.044480 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.00% | 84.17% |
| 全量 Macro-F1 | 86.65% | 89.60% |

验证集：修复 5 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_obfuscated_link_spam | 37 | 4 |
| lf_checkout_named_plug_spam | 10 | 2 |
| lf_promo_lexicon_net_spam | 335 | 18 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | c475e90e36f379ea4c897f6e92d9fc05236d3ef6becaa49c82021b3838ded571 | 438e46b777d80eed62535ecfdc9b982b0279c69987e36bd8398d68acae21393a |
| results/lf_votes.csv | 461b9696a528fd08488479047cca0fa3991be22a08c4c97901fe4f70b3b15baa | 4bde41f822116c9fd2fe30c2dc42ac932696acad9204111e9b40c1415c740eda |
| Snorkel/weak_labels.csv | b5d36f2de805892e926fe28864a39e88096d33ef307602d402229e5a2ccea00d | 05e5664ab6a1b16177064823cc0241911eaa7f48994a495739f3d10add9cde95 |

</details>
