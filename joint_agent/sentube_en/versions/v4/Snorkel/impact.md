# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1452 | 294 |
| LF 覆盖 | 4259 → 5061 | 521 → 698 |
| LF 新增 / 丢失覆盖 | 804 / 2 | 179 / 2 |
| 聚合输出 | 4259 → 5061 | 521 → 698 |
| 新增 / 丢失输出 | 804 / 2 | 179 / 2 |
| 预测变化样本 | 807 | 181 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 46 | 2 → 2 |
| 概率变化样本 | 1164 | 225 |
| 最大概率差的均值 | 0.001615 | 0.002648 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 31.46% | 42.51% |
| 全量 Macro-F1 | 49.28% | 55.27% |

验证集：修复 179 · 退化 2 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_third_person_declaration | 1245 | 204 |
| lf_critical_reaction | 222 | 98 |
| lf_at_mention_banter | 19 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | e80131a7732f011b250a741bc4d42378c077bd9dc2baf27a96ed613bbf1b4901 | a4d78a63f65edcfb43fe016be53c688974d6281cd8121270908abbace57aa070 |
| results/lf_votes.csv | c6cc2804dadbd697449c1c8494bd1358f37c669b588eac5e2aa0794f5c873144 | 9a4ae9b363b8aef0016d3c12ca17ed55cf75ed21680be6fb0ebcded13ade7464 |
| Snorkel/weak_labels.csv | 560fe15de9541449cca03d80fe2445418502691022e2f33bf6d0902b366900b1 | 6d7cf994bc8f11f68870bcf85767e421300918ed953e926f14c5401c8b89e23b |

</details>
