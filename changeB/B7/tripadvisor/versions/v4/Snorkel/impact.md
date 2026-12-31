# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1372 | 207 |
| LF 覆盖 | 11124 → 11276 | 1624 → 1654 |
| LF 新增 / 丢失覆盖 | 152 / 0 | 30 / 0 |
| 聚合输出 | 11124 → 11276 | 1624 → 1654 |
| 新增 / 丢失输出 | 152 / 0 | 30 / 0 |
| 预测变化样本 | 403 | 72 |
| 类别翻转 | 251 | 42 |
| 投票未变但聚合预测变化 | 47 | 8 |
| LF 冲突 | 1248 → 1331 | 186 → 197 |
| 概率变化样本 | 10526 | 1529 |
| 最大概率差的均值 | 0.039036 | 0.044897 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.86% | 83.11% |
| 全量 Macro-F1 | 78.77% | 81.87% |

验证集：修复 44 · 退化 21 · 新增误标 28


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_strong_intensity_lex | 733 | 111 |
| lf_neg_service_booking_mixup_lex | 421 | 69 |
| lf_neg_facility_shortfall_lex | 335 | 41 |
| lf_neg_tail_net_lex | 714 | 119 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f1abe9f26f1789f0923e423e7f9b394869b79bea084578f23f66f9cf96673a48 | 43eff015efe0e936dd44dcb3cccaf0c968041e96d484e6bfe143168924b2624a |
| results/lf_votes.csv | b7ee2b78f7407edd833af2e893cdcdf6c1d74a0dccedda4b0c7aafd3ca959771 | 7afc0ee1bbcc1f9fd6a23301eadb1e164922aecdc739e8bcd042ace207b69e7b |
| Snorkel/weak_labels.csv | 56a17927fce9da27d6ffe40fa772003fa6193e4d4417cfa83fddeb3c941a679b | daac7efe89dcc04b8630b6d8e0aed7d59e7e6b26b8cf2653e3319166e9ffc4e7 |

</details>
