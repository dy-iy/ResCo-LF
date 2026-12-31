# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 22051 | 2712 |
| LF 覆盖 | 35474 → 46017 | 4147 → 5693 |
| LF 新增 / 丢失覆盖 | 11504 / 961 | 1629 / 83 |
| 聚合输出 | 34261 → 44668 | 4013 → 5538 |
| 新增 / 丢失输出 | 12043 / 1636 | 1667 / 142 |
| 预测变化样本 | 13903 | 1842 |
| 类别翻转 | 224 | 33 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1505 → 2159 | 155 → 241 |
| 概率变化样本 | 14415 | 1899 |
| 最大概率差的均值 | 0.105402 | 0.112983 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.78% | 42.26% |
| 全量 Macro-F1 | 44.33% | 57.67% |

验证集：修复 1573 · 退化 75 · 新增误标 127


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_corporate_action | 2858 | 321 |
| lf_sports_game_report | 6316 | 969 |
| lf_scitech_digital_products | 5320 | 647 |
| lf_business_finance_lexicon | 8771 | 863 |
| lf_business_retail_consumer | 781 | 194 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1fc544e9c39e2e474b7cce1da74c4f536aadb84575d64f740522b68e790aa181 | cfc999f91062ce05d4d24034d494c88ade46feca7003ee2d58d256eff21ac795 |
| results/lf_votes.csv | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e | 36b390c8fd3e6bd1871bc099dac7e8d9c0429c25619eee1076b055eb1d6d5796 |
| simple_vote/weak_labels.csv | 23dcc1ba05afe69e77996cdacaac945ae844964cba05e59b08950ab84643e6f8 | f2c5579a05525781d9e59c270fc02a4ea9caf27a010d0742e7c8bf79fc286b87 |

</details>
