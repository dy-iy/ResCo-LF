# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 14599 | 1884 |
| LF 覆盖 | 22124 → 24012 | 2845 → 3084 |
| LF 新增 / 丢失覆盖 | 1888 / 0 | 239 / 0 |
| 聚合输出 | 22124 → 24012 | 2845 → 3084 |
| 新增 / 丢失输出 | 1888 / 0 | 239 / 0 |
| 预测变化样本 | 2249 | 284 |
| 类别翻转 | 361 | 45 |
| 投票未变但聚合预测变化 | 41 | 4 |
| LF 冲突 | 2081 → 3068 | 267 → 378 |
| 概率变化样本 | 16212 | 2082 |
| 最大概率差的均值 | 0.044262 | 0.044935 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 66.79% | 71.55% |
| 全量 Macro-F1 | 75.96% | 78.80% |

验证集：修复 204 · 退化 23 · 新增误标 80


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_lex_neg_transaction | 5625 | 700 |
| lf_lex_pos_return_intent | 6715 | 906 |
| lf_lex_neg_faint_mixed | 4192 | 520 |
| lf_struct_neg_service_dialogue | 1421 | 189 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | ac06cbce1f82c17b74be7ecb264eb7d106b1df83380ff26f38d11651f6c8e73f | 89051b5d908b8edc7bb8ac842b9a916c6d7c2b5d70bfe0b728b855f67c0a5bf2 |
| results/lf_votes.csv | bbb8c4b888ea47bdbbcaee5680be8befa3f0ec142d7e8a4f114f088d365bd0b2 | b019ebb791f5e15f9e3563883a245edb8d679bdb3cdb3200f36ee08cf2779ff2 |
| Snorkel/weak_labels.csv | 0f145233b4addc4933621d3af285916c848ba1430fabbcc366a6dbb66578f053 | eab8969ac280f1b59dff6cc8fed6624888172a07ae78d7914428f927e872d9ce |

</details>
