# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 10466 | 1299 |
| LF 覆盖 | 14553 → 15495 | 1835 → 1932 |
| LF 新增 / 丢失覆盖 | 1015 / 73 | 107 / 10 |
| 聚合输出 | 14009 → 14885 | 1769 → 1859 |
| 新增 / 丢失输出 | 1274 / 398 | 137 / 47 |
| 预测变化样本 | 1698 | 193 |
| 类别翻转 | 26 | 9 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1338 → 2024 | 160 → 250 |
| 概率变化样本 | 2690 | 317 |
| 最大概率差的均值 | 0.045155 | 0.042199 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 62.56% | 66.36% |
| 全量 Macro-F1 | 73.26% | 76.12% |

验证集：修复 119 · 退化 24 · 新增误标 27


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_quality_balance | 698 | 95 |
| lf_neg_dismissive_tone_balance | 4471 | 578 |
| lf_pos_endorsement_balance | 5289 | 645 |
| lf_pos_personal_rating_pattern | 1746 | 183 |
| lf_neg_regret_value_balance | 907 | 122 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 07ebbe8ce2a29c0e794fe1f0b4a674c8ae7e7f0ef9678628d103e8d9230af8c6 | e83d1839a0c2bd938ca8c117e0b7234da7f9138cd5ee8695756afde1096b9032 |
| results/lf_votes.csv | c46be36a9d8b1c2514c3ac4a328f7bf435256de32dd13a3acbbbbfedaca3a3d5 | 573f830c4d13a0bb0d7b011fa4f0a3a128836e52e92fbb53f859aeb35c6278c3 |
| simple_vote/weak_labels.csv | f03809ae6a8d79d0341aa850bd514abf6671c945fe3963c6c2dc18348d55e9fe | b805bc3ef0a2647d8a46946b84ef4fbb6df5c00defeded87952a7eb624227ac8 |

</details>
