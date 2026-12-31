# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 5845 | 746 |
| LF 覆盖 | 47099 → 48333 | 5801 → 6003 |
| LF 新增 / 丢失覆盖 | 1234 / 0 | 202 / 0 |
| 聚合输出 | 47099 → 48333 | 5801 → 6003 |
| 新增 / 丢失输出 | 1234 / 0 | 202 / 0 |
| 预测变化样本 | 1692 | 238 |
| 类别翻转 | 458 | 36 |
| 投票未变但聚合预测变化 | 206 | 15 |
| LF 冲突 | 2391 → 2584 | 216 → 232 |
| 概率变化样本 | 46886 | 5887 |
| 最大概率差的均值 | 0.024672 | 0.026360 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.66% | 45.40% |
| 全量 Macro-F1 | 58.79% | 60.50% |

验证集：修复 220 · 退化 11 · 新增误标 17


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_statline | 460 | 259 |
| lf_biz_corporate_context | 3018 | 243 |
| lf_scitech_research_device | 764 | 90 |
| lf_sports_league_roster | 1037 | 100 |
| lf_biz_deal_currency | 769 | 92 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7a7cf9b2ae3ed38d825a2c431c20b040f9353b2ab728009f689dc64d1fc443c8 | 90ee8c8cd57289b22e19623f628b02a34c96826cbe6cb3205be177db531be7b8 |
| results/lf_votes.csv | f6ae753dd8e1859e63c506539706d5ed25d237aa57ede9659c550d2ffc41dbf5 | a606d1dba05bff772cd3efc8ee69ed2dc9bb62db7fc981524b21c699e35407a0 |
| Snorkel/weak_labels.csv | 9a540b2e3494b992a12c84520d4e922db589572840671eabb7e1c4f8ab29dbd0 | ba035560380e6940a73b1aa40bb7aceac67e4ff97759b22fbf7ed731e58ca68b |

</details>
