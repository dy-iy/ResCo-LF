# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 336 | 38 |
| LF 覆盖 | 864 → 877 | 73 → 82 |
| LF 新增 / 丢失覆盖 | 45 / 32 | 9 / 0 |
| 聚合输出 | 864 → 877 | 73 → 82 |
| 新增 / 丢失输出 | 45 / 32 | 9 / 0 |
| 预测变化样本 | 151 | 19 |
| 类别翻转 | 74 | 10 |
| 投票未变但聚合预测变化 | 66 | 9 |
| LF 冲突 | 1 → 23 | 1 → 1 |
| 概率变化样本 | 823 | 78 |
| 最大概率差的均值 | 0.082581 | 0.113566 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.50% | 60.00% |
| 全量 Macro-F1 | 71.28% | 70.35% |

验证集：修复 11 · 退化 8 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 145 | 18 |
| lf_checkout_cta_spam | 129 | 9 |
| lf_anniversary_reflection_ham | 10 | 3 |
| lf_like_begging_spam | 48 | 7 |
| lf_short_pure_interjection_ham | 37 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 65c83f3fd5b3e45084fab370870f1fe512712a0c5234510d333a5b1be08e9776 | d1a13c81965cc63869f1903285d5ff10b46b9906c473b8e548f773de87962063 |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | a2ad520d535e5dc421222c610d7684507819d2ae48f5c9d6c2d07b321fe8bcd2 |
| Snorkel/weak_labels.csv | d94484d483382640cf22ec8ac0f6a7bd5916224e9fb2bc5d0f4ee3dc5efafdbe | d496955b5886245530fed02c6113225b244c998557403e3e1340962d4970bf9b |

</details>
