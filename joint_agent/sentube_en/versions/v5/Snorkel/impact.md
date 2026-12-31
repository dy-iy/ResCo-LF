# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2833 | 429 |
| LF 覆盖 | 5061 → 6318 | 698 → 878 |
| LF 新增 / 丢失覆盖 | 1257 / 0 | 180 / 0 |
| 聚合输出 | 5061 → 6318 | 698 → 878 |
| 新增 / 丢失输出 | 1257 / 0 | 180 / 0 |
| 预测变化样本 | 1297 | 185 |
| 类别翻转 | 40 | 5 |
| 投票未变但聚合预测变化 | 8 | 0 |
| LF 冲突 | 46 → 62 | 2 → 3 |
| 概率变化样本 | 1790 | 260 |
| 最大概率差的均值 | 0.005925 | 0.005572 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 42.51% | 53.87% |
| 全量 Macro-F1 | 55.27% | 68.16% |

验证集：修复 182 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_obfuscated_domain_bait | 59 | 10 |
| lf_laughter_chat_lex | 2511 | 378 |
| lf_discount_code_offer | 10 | 4 |
| lf_timestamp_commentary | 313 | 44 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a4d78a63f65edcfb43fe016be53c688974d6281cd8121270908abbace57aa070 | e6d0e9727fb24f5b5bb3eee4b163aadd88dd74ea4a26c18591d9997a7c93aa40 |
| results/lf_votes.csv | 9a4ae9b363b8aef0016d3c12ca17ed55cf75ed21680be6fb0ebcded13ade7464 | d5660b942cb50cb7cc8aa149f1bc8b1eec626eb209d46f0187e5538dbeaf41d5 |
| Snorkel/weak_labels.csv | 6d7cf994bc8f11f68870bcf85767e421300918ed953e926f14c5401c8b89e23b | 5848fc60c17c3c8dde4f9dc2631b083af0b5a1e914a55079d8b25ac1c2b5c07c |

</details>
