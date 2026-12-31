# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2260 | 280 |
| LF 覆盖 | 4954 → 5671 | 762 → 832 |
| LF 新增 / 丢失覆盖 | 720 / 3 | 71 / 1 |
| 聚合输出 | 4941 → 5649 | 761 → 832 |
| 新增 / 丢失输出 | 725 / 17 | 72 / 1 |
| 预测变化样本 | 743 | 73 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 20 → 46 | 1 → 0 |
| 概率变化样本 | 761 | 73 |
| 最大概率差的均值 | 0.033017 | 0.022784 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 47.44% | 51.94% |
| 全量 Macro-F1 | 77.70% | 80.53% |

验证集：修复 72 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_opinion_netpolarity_lexicon | 1933 | 236 |
| lf_first_person_ownership | 750 | 94 |
| lf_short_product_reaction | 606 | 71 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e43c0d2456795c03de8f4ed85c44768c44ef90dbd1f6f3bc8e8cbf05ec4cb64c | cb473655793637fd55720423c3a8563ac62306b98ce4985cf22c005fde84d53b |
| results/lf_votes.csv | ceb03993eec6a5f3577e125e14087adcee199599ecf137f89b89b719fbfbedc9 | d2a79d912338ba44a6016a78020a54ca2d619cfbb6489c6ca559cd3ac58e6174 |
| simple_vote/weak_labels.csv | 657288391201ab7230f34770193ad19d7c190c29b9b78832adca00aeed8c89a5 | 06b1e49e9f5e1913eab861c6beb332314770d363e159b56113bf80fd4ecc943d |

</details>
