# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 191 | 28 |
| LF 覆盖 | 1223 → 1245 | 97 → 106 |
| LF 新增 / 丢失覆盖 | 22 / 0 | 9 / 0 |
| 聚合输出 | 1223 → 1245 | 97 → 106 |
| 新增 / 丢失输出 | 22 / 0 | 9 / 0 |
| 预测变化样本 | 43 | 13 |
| 类别翻转 | 21 | 4 |
| 投票未变但聚合预测变化 | 12 | 1 |
| LF 冲突 | 11 → 32 | 4 → 4 |
| 概率变化样本 | 928 | 89 |
| 最大概率差的均值 | 0.011736 | 0.030904 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 76.67% | 85.83% |
| 全量 Macro-F1 | 84.33% | 91.07% |

验证集：修复 11 · 退化 0 · 新增误标 2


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
| Snorkel/metrics.json | 6eaed7aaa7c10ce71be140395db2ef136614008abfd2b0574f9a75f243d9eb26 | cce048cb330a4010df8b942703bde9048802ce6fa0d172dc739a9cde7629e2d2 |
| results/lf_votes.csv | bce0e30ab86495c2aaf1bb5bc0cf845a69bd2508a01dd82c0c092fdbbc3bdfec | 2e4bb136f9678eb2bb3b2113a2381c20c02bd1f3d8f42fdcf73b666fb8bf8538 |
| Snorkel/weak_labels.csv | ba983dbca9d9264fb3712eed5e456aa12cf28bff317586fbd74d550c8261c350 | 976f9c7b011259ca6cb55ddf45e5a80018328e0b1c9cde18979bc5bc0dc0ecf5 |

</details>
