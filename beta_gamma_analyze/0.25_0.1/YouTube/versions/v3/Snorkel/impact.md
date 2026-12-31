# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 122 | 19 |
| LF 覆盖 | 864 → 930 | 73 → 82 |
| LF 新增 / 丢失覆盖 | 66 / 0 | 9 / 0 |
| 聚合输出 | 864 → 930 | 73 → 82 |
| 新增 / 丢失输出 | 66 / 0 | 9 / 0 |
| 预测变化样本 | 76 | 13 |
| 类别翻转 | 10 | 4 |
| 投票未变但聚合预测变化 | 9 | 1 |
| LF 冲突 | 1 → 21 | 1 → 1 |
| 概率变化样本 | 745 | 62 |
| 最大概率差的均值 | 0.014756 | 0.037627 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.50% | 62.50% |
| 全量 Macro-F1 | 71.28% | 72.87% |

验证集：修复 9 · 退化 3 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 6 | 1 |
| lf_short_fan_casual_ham | 89 | 12 |
| lf_comment_upvote_plea_spam | 32 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 65c83f3fd5b3e45084fab370870f1fe512712a0c5234510d333a5b1be08e9776 | d16260a35d36b77d10f88a19716ef9e16fff048760b3510c940e1371a6f97067 |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | 0e3a47f30cab37a84924132b39ede7b91452822eff6a9af16a690ff6db8fd3cf |
| Snorkel/weak_labels.csv | d94484d483382640cf22ec8ac0f6a7bd5916224e9fb2bc5d0f4ee3dc5efafdbe | cdb9629a003efa5cb17c2051cda629264ff6805c9babc1e1f771b77828c563c3 |

</details>
