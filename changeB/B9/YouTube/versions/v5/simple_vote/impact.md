# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 420 | 20 |
| LF 覆盖 | 1009 → 1164 | 99 → 108 |
| LF 新增 / 丢失覆盖 | 155 / 0 | 9 / 0 |
| 聚合输出 | 991 → 1146 | 98 → 108 |
| 新增 / 丢失输出 | 157 / 2 | 10 / 0 |
| 预测变化样本 | 159 | 10 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 25 → 26 | 4 → 4 |
| 概率变化样本 | 160 | 10 |
| 最大概率差的均值 | 0.046530 | 0.038889 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.83% | 89.17% |
| 全量 Macro-F1 | 88.81% | 93.89% |

验证集：修复 10 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_domain_promo_spam | 246 | 10 |
| lf_personal_meta_ham | 38 | 3 |
| lf_subscribe_channel_promo_spam | 138 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | bb805f660a9fac5aa1012370e224a62825eb76569f17bda1b472ad55467dcd67 | 786b4827c531fd073c5adaa84f91fbba25e94c43fd9d8b2f52bc1bb7068a4144 |
| results/lf_votes.csv | 6cd9e808d97f1277bab9e575cee242cd2f068d062271fdcec542f885f89db6a0 | 3a09753732d1a27772fb777242acc8527af09476674fedcdf7a00825da7b5955 |
| simple_vote/weak_labels.csv | 8c6d711b8c0ef7a64db0d45fc467c9656c90f96881df46df23c18c370fa2ea53 | c75bcad8b3c5784556fffdc6c3da8cd62933de36f8915ce4d81f8721c9d9ac90 |

</details>
