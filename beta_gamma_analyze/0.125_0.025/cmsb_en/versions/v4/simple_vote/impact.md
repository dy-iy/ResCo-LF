# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 157 | 22 |
| LF 覆盖 | 554 → 661 | 71 → 90 |
| LF 新增 / 丢失覆盖 | 107 / 0 | 19 / 0 |
| 聚合输出 | 551 → 658 | 71 → 90 |
| 新增 / 丢失输出 | 107 / 0 | 19 / 0 |
| 预测变化样本 | 107 | 19 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 7 | 0 → 0 |
| 概率变化样本 | 108 | 19 |
| 最大概率差的均值 | 0.029347 | 0.036538 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.62% | 31.15% |
| 全量 Macro-F1 | 37.94% | 45.20% |

验证集：修复 17 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_mkr_context | 104 | 14 |
| lf_sexist_apology_dismissal | 33 | 4 |
| lf_nonsexist_meta_sexism_reject | 3 | 2 |
| lf_sexist_negative_trait_generalization | 19 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cb0f4e53830b6d06338726274ef3a1b98b66e4fee4a99cda2ac514f584832c09 | 1d3301e32291927fd2ddc8fbdd9de98fe744e95fd9ea1354df7ae20dd4fd4245 |
| results/lf_votes.csv | 645743c400d0584813f2b97c744a7b485437939302a8585d1328e416cbed2c6f | 81dc74895808e190694d11e8dac355c21282e76ee5b75d66fc927bc989c53bbd |
| simple_vote/weak_labels.csv | 9def825ee96cd92fd58e38548ff62a4e5e1a15e5b329b487dff9d6a9576a1a41 | b858d6a7aba4462deaa148f668b75673a78ef38784585c49a4546179ef6fb9c5 |

</details>
