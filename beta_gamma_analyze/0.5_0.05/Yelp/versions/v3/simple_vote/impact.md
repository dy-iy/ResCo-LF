# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 7309 | 894 |
| LF 覆盖 | 13941 → 15726 | 1783 → 2031 |
| LF 新增 / 丢失覆盖 | 2703 / 918 | 346 / 98 |
| 聚合输出 | 13587 → 15364 | 1740 → 1990 |
| 新增 / 丢失输出 | 2915 / 1138 | 371 / 121 |
| 预测变化样本 | 4178 | 509 |
| 类别翻转 | 125 | 17 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 574 → 690 | 70 → 73 |
| 概率变化样本 | 4337 | 532 |
| 最大概率差的均值 | 0.070362 | 0.069667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.03% | 48.79% |
| 全量 Macro-F1 | 55.10% | 63.64% |

验证集：修复 358 · 退化 63 · 新增误标 30


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 1830 | 230 |
| lf_pos_short_superlative | 1459 | 194 |
| lf_neg_staff_friction_balance | 2389 | 291 |
| lf_neg_ok_but_balance | 1806 | 208 |
| lf_neg_contrast_tail_balance | 1382 | 160 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9457bb49b8e35eb1fbda030d2f11c406539a8f3331fb61d665ae0009b9876f3d | e9b7a760053e9b2c0cd486aeb6e5da869a586ccd5b77464982f3711e7e1016bf |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | 0e9d60a550156b06dafae221721dfe796ae331ceaec091d589a59587abc99e3a |
| simple_vote/weak_labels.csv | 6fb5166b7010a8ff97ece2e9a81efe79347e32875bac16be66326e6ca29aa7a8 | 685b10b4b10835a6da21df8634a4478e5568462e84d52b507ed4423c198cbf60 |

</details>
