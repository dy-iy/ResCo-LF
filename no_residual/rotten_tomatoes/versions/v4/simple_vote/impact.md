# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 256 | 39 |
| LF 覆盖 | 2875 → 2927 | 370 → 371 |
| LF 新增 / 丢失覆盖 | 75 / 23 | 9 / 8 |
| 聚合输出 | 2810 → 2863 | 360 → 363 |
| 新增 / 丢失输出 | 90 / 37 | 12 / 9 |
| 预测变化样本 | 127 | 22 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 108 → 108 | 13 → 11 |
| 概率变化样本 | 144 | 24 |
| 最大概率差的均值 | 0.007643 | 0.011346 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.89% | 28.92% |
| 全量 Macro-F1 | 41.33% | 42.94% |

验证集：修复 12 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 12 | 6 |
| lf_pos_lexicon_balance | 13 | 6 |
| lf_new_pos_praise_tail | 58 | 11 |
| lf_new_neg_sarcasm_mock | 27 | 10 |
| lf_new_neg_limited_framing | 154 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 3de1bb1231e917ed1707870d3434ccff61e4ee959a87a0d23e8cd31a38d0c8e8 | 4012accda693e8a3c38fe1e44b6ed7a9c128626eafe05e20889ad23496e91aa0 |
| results/lf_votes.csv | aae576bd151af5147c9c3e7c2d98e8491eaa856caef27ae9d3e75d95abce6948 | b912695d89006a8524e49eefd9443b7700052582b3ff4b9307a3a8ed753756d1 |
| simple_vote/weak_labels.csv | 6df5e2937a94a86fad2d3d87ad3d78efa7aac9572191966f00efa2af4d9844bc | 59f82a13c288963bc42c9987be8056f42c6250940a134ad76d68760a0894ffc5 |

</details>
