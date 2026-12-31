# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 863 | 68 |
| LF 覆盖 | 864 → 1223 | 73 → 97 |
| LF 新增 / 丢失覆盖 | 362 / 3 | 25 / 1 |
| 聚合输出 | 864 → 1223 | 73 → 97 |
| 新增 / 丢失输出 | 362 / 3 | 25 / 1 |
| 预测变化样本 | 406 | 30 |
| 类别翻转 | 41 | 4 |
| 投票未变但聚合预测变化 | 31 | 3 |
| LF 冲突 | 1 → 11 | 1 → 4 |
| 概率变化样本 | 1223 | 98 |
| 最大概率差的均值 | 0.123202 | 0.147579 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.50% | 76.67% |
| 全量 Macro-F1 | 71.28% | 84.33% |

验证集：修复 26 · 退化 3 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 12 | 1 |
| lf_short_neutral_comment_ham | 270 | 34 |
| lf_checkout_spam | 417 | 26 |
| lf_years_nostalgia_ham | 22 | 6 |
| lf_link_only_promo_spam | 195 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 65c83f3fd5b3e45084fab370870f1fe512712a0c5234510d333a5b1be08e9776 | 6eaed7aaa7c10ce71be140395db2ef136614008abfd2b0574f9a75f243d9eb26 |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | bce0e30ab86495c2aaf1bb5bc0cf845a69bd2508a01dd82c0c092fdbbc3bdfec |
| Snorkel/weak_labels.csv | d94484d483382640cf22ec8ac0f6a7bd5916224e9fb2bc5d0f4ee3dc5efafdbe | ba983dbca9d9264fb3712eed5e456aa12cf28bff317586fbd74d550c8261c350 |

</details>
