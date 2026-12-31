# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 10314 | 1418 |
| LF 覆盖 | 16380 → 18584 | 2065 → 2369 |
| LF 新增 / 丢失覆盖 | 2225 / 21 | 309 / 5 |
| 聚合输出 | 16380 → 18584 | 2065 → 2369 |
| 新增 / 丢失输出 | 2225 / 21 | 309 / 5 |
| 预测变化样本 | 2425 | 341 |
| 类别翻转 | 179 | 27 |
| 投票未变但聚合预测变化 | 32 | 3 |
| LF 冲突 | 777 → 970 | 91 → 120 |
| 概率变化样本 | 13220 | 1627 |
| 最大概率差的均值 | 0.046951 | 0.051871 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 48.16% | 55.58% |
| 全量 Macro-F1 | 61.29% | 66.89% |

验证集：修复 292 · 退化 10 · 新增误标 44


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 102 | 18 |
| lf_pos_short_enthusiasm | 4523 | 601 |
| lf_pos_consensus_good | 5149 | 739 |
| lf_neg_final_verdict_lexicon | 1916 | 261 |
| lf_neg_goodfood_badservice | 1324 | 167 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8cccb31df3a1b475eaba27eebdcfd96882722c0e78abdce78bbfc3d0630ccef3 | 4cfd3753352fb994b7091b1652eca4706800745217e4aec8e575584e7488a7fc |
| results/lf_votes.csv | bba65bf44695546611dbddad9ab7d8e7c972fce8b26da7f02148a014b7186910 | 35b643a1a092d59f505b501a2d0e36124b815b87770a2d72d636a820ebdc23e3 |
| Snorkel/weak_labels.csv | bc99e92be413afa5badbb9892e6dbe5a113138f9c9a34080fa837bd1a6e0c10d | 0e26f0b5e303ac21281095126b5a820e62385abe0d9d7af989d65247f129745f |

</details>
