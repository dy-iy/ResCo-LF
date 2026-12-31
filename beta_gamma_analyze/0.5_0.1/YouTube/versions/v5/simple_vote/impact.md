# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 311 | 20 |
| LF 覆盖 | 1245 → 1306 | 106 → 112 |
| LF 新增 / 丢失覆盖 | 63 / 2 | 6 / 0 |
| 聚合输出 | 1215 → 1269 | 106 → 112 |
| 新增 / 丢失输出 | 64 / 10 | 6 / 0 |
| 预测变化样本 | 74 | 6 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 32 → 38 | 4 → 1 |
| 概率变化样本 | 74 | 9 |
| 最大概率差的均值 | 0.021748 | 0.033333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 87.50% | 92.50% |
| 全量 Macro-F1 | 92.88% | 95.73% |

验证集：修复 6 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_years_nostalgia_ham | 4 | 3 |
| lf_subscribe_request_any | 102 | 5 |
| lf_thumb_bait_spam | 28 | 7 |
| lf_obfuscated_url_fullwidth | 167 | 3 |
| lf_attraction_praise_ham | 12 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e41eaefac238c14c634b19d4fdd377306025ba8ab7738e7cb2e018e535d056da | 8a79130bf1104c84bc3b30d9fd6f7f514e8fcd079414976c84eaf1df4a25cff0 |
| results/lf_votes.csv | 2e4bb136f9678eb2bb3b2113a2381c20c02bd1f3d8f42fdcf73b666fb8bf8538 | cf77763cf80f4ca0930e558fce5e85377e6ba463d3ceef24ac4b949f8e14f915 |
| simple_vote/weak_labels.csv | 8af889597271b684412102370fb5911a17d011ce458c97b13150d2ec1f3e1751 | 38463ebeb96de4d55054735310b0621f35c07426459d772611927b2671421b36 |

</details>
