# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 3324 | 382 |
| LF 覆盖 | 1043 → 3748 | 97 → 430 |
| LF 新增 / 丢失覆盖 | 2705 / 0 | 333 / 0 |
| 聚合输出 | 1039 → 3731 | 97 → 429 |
| 新增 / 丢失输出 | 2705 / 13 | 333 / 1 |
| 预测变化样本 | 2718 | 334 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 39 → 62 | 3 → 5 |
| 概率变化样本 | 2737 | 335 |
| 最大概率差的均值 | 0.120457 | 0.104453 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.81% | 26.53% |
| 全量 Macro-F1 | 49.13% | 64.47% |

验证集：修复 333 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_opinion_lexicon_balance | 3324 | 382 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | dfcc7b77011c846890d68377d91e3a94ae3bb6c833d82fe369678329bd9dcbed | 810e789fedb590ce7cb95b220647cbbd392f3fa37a8ae3f764f3577e4c0fcbfb |
| results/lf_votes.csv | c3aa10a0bcd2e874054cf9b97b91bc4ee2dcc78eac8d3aab88395795fdd45e53 | d766381b88849690f891dc17a657e9f2840e9c24e7f6b6aad87ead2c6fdda5e8 |
| simple_vote/weak_labels.csv | bd472ef77ccb3f94f6ad83dfe5b3342da84b2481e37a7d69da470cfdd9b91a76 | 57e8bbed520f5f8f9ef2e0a2247b7a51745896e099129e62e091e31916fe7e66 |

</details>
