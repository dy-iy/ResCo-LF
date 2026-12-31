# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 10725 | 1375 |
| LF 覆盖 | 13941 → 16380 | 1783 → 2065 |
| LF 新增 / 丢失覆盖 | 3059 / 620 | 357 / 75 |
| 聚合输出 | 13941 → 16380 | 1783 → 2065 |
| 新增 / 丢失输出 | 3059 / 620 | 357 / 75 |
| 预测变化样本 | 4017 | 472 |
| 类别翻转 | 338 | 40 |
| 投票未变但聚合预测变化 | 79 | 7 |
| LF 冲突 | 574 → 777 | 70 → 91 |
| 概率变化样本 | 15178 | 1830 |
| 最大概率差的均值 | 0.083229 | 0.077579 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.50% | 48.16% |
| 全量 Macro-F1 | 55.40% | 61.29% |

验证集：修复 309 · 退化 56 · 新增误标 88


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 1805 | 232 |
| lf_neg_mild_mediocrity | 1960 | 238 |
| lf_pos_warm_return_endorsement | 5222 | 723 |
| lf_pos_best_superlative | 2918 | 346 |
| lf_neg_turnaround_conclusion | 1461 | 170 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6e72348bef6afa2a4d71d2d87d9733d3e53f52da1dccf8c9f96b3208239c543e | 8cccb31df3a1b475eaba27eebdcfd96882722c0e78abdce78bbfc3d0630ccef3 |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | bba65bf44695546611dbddad9ab7d8e7c972fce8b26da7f02148a014b7186910 |
| Snorkel/weak_labels.csv | 16feff5140b03bb5a1398259e2bc00afe24abf777b6e7801a411a0e06715a589 | bc99e92be413afa5badbb9892e6dbe5a113138f9c9a34080fa837bd1a6e0c10d |

</details>
