# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 191 | 28 |
| LF 覆盖 | 1223 → 1245 | 97 → 106 |
| LF 新增 / 丢失覆盖 | 22 / 0 | 9 / 0 |
| 聚合输出 | 1213 → 1215 | 96 → 106 |
| 新增 / 丢失输出 | 22 / 20 | 10 / 0 |
| 预测变化样本 | 42 | 10 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 11 → 32 | 4 → 4 |
| 概率变化样本 | 43 | 10 |
| 最大概率差的均值 | 0.012653 | 0.038889 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 79.17% | 87.50% |
| 全量 Macro-F1 | 87.65% | 92.88% |

验证集：修复 10 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spaced_domain_redirect | 9 | 4 |
| lf_opinion_critique_no_promo_ham | 60 | 16 |
| lf_subscribe_cta_with_link | 78 | 5 |
| lf_engagement_bait_imperative | 31 | 2 |
| lf_obfuscated_shortlink_redirect | 22 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 5e5b64df1f8ebe280b4655805f0854eb6081d3379386167f0132a98361e001ad | e41eaefac238c14c634b19d4fdd377306025ba8ab7738e7cb2e018e535d056da |
| results/lf_votes.csv | bce0e30ab86495c2aaf1bb5bc0cf845a69bd2508a01dd82c0c092fdbbc3bdfec | 2e4bb136f9678eb2bb3b2113a2381c20c02bd1f3d8f42fdcf73b666fb8bf8538 |
| simple_vote/weak_labels.csv | 3359b24a63b850e17435c8e9117860360d0339225bc85cc64f5f8521426e3b30 | 8af889597271b684412102370fb5911a17d011ce458c97b13150d2ec1f3e1751 |

</details>
