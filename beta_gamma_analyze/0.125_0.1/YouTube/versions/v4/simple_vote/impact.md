# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 340 | 27 |
| LF 覆盖 | 1118 → 1191 | 94 → 100 |
| LF 新增 / 丢失覆盖 | 73 / 0 | 6 / 0 |
| 聚合输出 | 1116 → 1187 | 93 → 99 |
| 新增 / 丢失输出 | 74 / 3 | 6 / 0 |
| 预测变化样本 | 77 | 6 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 7 | 1 → 1 |
| 概率变化样本 | 78 | 6 |
| 最大概率差的均值 | 0.022835 | 0.025000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 74.17% | 79.17% |
| 全量 Macro-F1 | 82.72% | 86.21% |

验证集：修复 6 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_promo_imperative_lexicon | 274 | 18 |
| lf_song_appreciation_ham | 48 | 8 |
| lf_video_link_engagement_spam | 26 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 79e1ab7d0a2dd877ec6f0076c7b0ed590c46673bd0685924afd6166ae80762f6 | 73155702483374aaca27e1d88d0d8402e3f5e1ec7c64717285eb8e5db326d218 |
| results/lf_votes.csv | ed00e02e12b178bef46ca30d6c3f14e138f20c1f76f912caf63f5b5a1e2c08af | b70960da8f6b95e4fedcd672768fb6f53c73c655392e5abb6ce754a31085cde2 |
| simple_vote/weak_labels.csv | 544b56d6e86f7eaa74a1ea0187474094ec56524ea0613acc7d26c2acd0887be7 | 16592ed54a7013a42c31bcc86f28d0f228e767bc1d082ea2942071226a0f7880 |

</details>
