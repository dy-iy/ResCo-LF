# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2645 | 374 |
| LF 覆盖 | 11214 → 11430 | 1627 → 1652 |
| LF 新增 / 丢失覆盖 | 227 / 11 | 26 / 1 |
| 聚合输出 | 10766 → 10837 | 1558 → 1571 |
| 新增 / 丢失输出 | 432 / 361 | 62 / 49 |
| 预测变化样本 | 837 | 115 |
| 类别翻转 | 44 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1453 → 1965 | 211 → 282 |
| 概率变化样本 | 1412 | 194 |
| 最大概率差的均值 | 0.032995 | 0.030610 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.87% | 79.84% |
| 全量 Macro-F1 | 81.91% | 81.76% |

验证集：修复 29 · 退化 48 · 新增误标 37


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 268 | 32 |
| lf_neg_hygiene_comfort_lexbal | 1777 | 260 |
| lf_neg_overall_verdict_tail_lexbal | 851 | 120 |
| lf_neg_no_resolution_pattern | 138 | 20 |
| lf_neg_multiaspect_net_lexbal | 401 | 67 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0076f353dff3e29fb5e94ad0dfd5b1756c04cddaa89ef3a211c39c30ceb3419a | 3e954e02cdd67095100038d82ebe1fa5baf7a44d50634bac80de970b117ce074 |
| results/lf_votes.csv | ac4ac9981cb48ba71f43dab6dac58a1f87ca7b0b76cc7eb8f7cc373d62c2a420 | 282a0ec26f513398873ea941c31fa96317f4318cc7722ee517e98d92a280ce91 |
| simple_vote/weak_labels.csv | fd2808247a3a46d95bbc101d7bbb2434167ed847ca1f192ea1850b2590689fd1 | 950f25f38b4915811e386e836cc1b90afa1edae023bc6b390600c0f70d78e615 |

</details>
