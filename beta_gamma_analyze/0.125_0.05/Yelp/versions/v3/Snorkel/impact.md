# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 19018 | 2466 |
| LF 覆盖 | 13941 → 21431 | 1783 → 2746 |
| LF 新增 / 丢失覆盖 | 7490 / 0 | 963 / 0 |
| 聚合输出 | 13941 → 21431 | 1783 → 2746 |
| 新增 / 丢失输出 | 7490 / 0 | 963 / 0 |
| 预测变化样本 | 7849 | 1017 |
| 类别翻转 | 359 | 54 |
| 投票未变但聚合预测变化 | 18 | 3 |
| LF 冲突 | 574 → 1842 | 70 → 236 |
| 概率变化样本 | 19493 | 2423 |
| 最大概率差的均值 | 0.133509 | 0.134781 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.50% | 61.37% |
| 全量 Macro-F1 | 55.40% | 68.86% |

验证集：修复 778 · 退化 23 · 新增误标 239


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_short_endorsement | 2748 | 382 |
| lf_neg_complaint_narrative | 2047 | 265 |
| lf_neg_lexicon_discourse | 2700 | 299 |
| lf_neg_mediocre_framing | 1788 | 223 |
| lf_pos_lexicon_discourse | 14170 | 1867 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6e72348bef6afa2a4d71d2d87d9733d3e53f52da1dccf8c9f96b3208239c543e | 16cc875599fdd8df42faab775a94cddec0c3a9df67bd298bbca0fb955a70b67f |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | 3e6536df65848ecee49a789f504e0d8ed9e253917222c87656ad17de3270f452 |
| Snorkel/weak_labels.csv | 16feff5140b03bb5a1398259e2bc00afe24abf777b6e7801a411a0e06715a589 | d5c7d27d8ac4231ed1c9f4aa6658c1a41ddf057db4d2ba3c51518dc32c9c3255 |

</details>
