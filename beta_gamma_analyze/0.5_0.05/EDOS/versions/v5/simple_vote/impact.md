# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 530 | 97 |
| LF 覆盖 | 4503 → 4704 | 678 → 696 |
| LF 新增 / 丢失覆盖 | 292 / 91 | 40 / 22 |
| 聚合输出 | 4431 → 4630 | 660 → 683 |
| 新增 / 丢失输出 | 302 / 103 | 49 / 26 |
| 预测变化样本 | 406 | 75 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 92 → 95 | 22 → 16 |
| 概率变化样本 | 411 | 77 |
| 最大概率差的均值 | 0.014655 | 0.018917 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.00% | 30.10% |
| 全量 Macro-F1 | 37.23% | 38.46% |

验证集：修复 38 · 退化 16 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_dehumanizing_description | 30 | 10 |
| lf_new_class0_generic_profanity | 134 | 32 |
| lf_new_class0_relationship_advice_conversation | 304 | 49 |
| lf_new_class1_women_negative_essence | 71 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0fc427f3ec4fc052ae4d7256c3ad29a0ff2cb427e3dbfbb80baa53fcca49f80a | 9c4167948392fa9971a3e491c069c10f89f63fc1458aa46b6c25d5572b65b353 |
| results/lf_votes.csv | 9b9a2de7cb0ab9d6ed21a66e4c3a1cee6aabd1e5d146779814e83f5f585411d8 | aa3085c782dc7b42406a68031455003b699c34e44c68efbc3b267158765b134c |
| simple_vote/weak_labels.csv | e8f2c8388676c2fc23c6144e876f2c9c8fef526c964ffb366c8866e24deb5dad | 7f52c14e180269d78c8f6eac713db3e93bafdd16a8caf276fb4bddb09a636169 |

</details>
