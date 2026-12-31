# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 311 | 20 |
| LF 覆盖 | 1245 → 1306 | 106 → 112 |
| LF 新增 / 丢失覆盖 | 63 / 2 | 6 / 0 |
| 聚合输出 | 1245 → 1306 | 106 → 112 |
| 新增 / 丢失输出 | 63 / 2 | 6 / 0 |
| 预测变化样本 | 162 | 7 |
| 类别翻转 | 97 | 1 |
| 投票未变但聚合预测变化 | 2 | 1 |
| LF 冲突 | 32 → 38 | 4 → 1 |
| 概率变化样本 | 972 | 84 |
| 最大概率差的均值 | 0.017933 | 0.021545 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 85.83% | 89.17% |
| 全量 Macro-F1 | 91.07% | 92.25% |

验证集：修复 5 · 退化 1 · 新增误标 2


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
| Snorkel/metrics.json | cce048cb330a4010df8b942703bde9048802ce6fa0d172dc739a9cde7629e2d2 | 0790dbcfede63a3ab31aa8be9fec47ca9b3bceff00fcef748fced884a39e9844 |
| results/lf_votes.csv | 2e4bb136f9678eb2bb3b2113a2381c20c02bd1f3d8f42fdcf73b666fb8bf8538 | cf77763cf80f4ca0930e558fce5e85377e6ba463d3ceef24ac4b949f8e14f915 |
| Snorkel/weak_labels.csv | 976f9c7b011259ca6cb55ddf45e5a80018328e0b1c9cde18979bc5bc0dc0ecf5 | 963fa5492f14de64628a266d033c68b9f70397830d7e744a3b83823dc1aa86c4 |

</details>
