# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1983 | 270 |
| LF 覆盖 | 6937 → 7266 | 1006 → 1052 |
| LF 新增 / 丢失覆盖 | 341 / 12 | 47 / 1 |
| 聚合输出 | 6937 → 7266 | 1006 → 1052 |
| 新增 / 丢失输出 | 341 / 12 | 47 / 1 |
| 预测变化样本 | 453 | 67 |
| 类别翻转 | 100 | 19 |
| 投票未变但聚合预测变化 | 24 | 6 |
| LF 冲突 | 594 → 657 | 91 → 103 |
| 概率变化样本 | 6269 | 894 |
| 最大概率差的均值 | 0.041325 | 0.040453 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 47.72% | 49.60% |
| 全量 Macro-F1 | 62.28% | 63.70% |

验证集：修复 46 · 退化 11 · 新增误标 20


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_diplomacy | 171 | 23 |
| lf_sci_nature_space_balance_lex | 918 | 117 |
| lf_sports_highlight_video_struct | 199 | 22 |
| lf_biz_career_balance_lex | 372 | 60 |
| lf_world_outbreak_crisis_balance_lex | 391 | 63 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f47d78121d4c775d86a4ef6399117f818b047ca0c418adeab67fbdf4a80a19e7 | 270ea7841178cf22e530b8260c25d07f1865eea7a2482519096ae10c7d2ffe55 |
| results/lf_votes.csv | 0b84b05c0b02c456427401a5265ef68b18ae19b385cc40aa1bbd5a0918b63f17 | e3e8502e289c278c4c2babeb5623c8caa749fe819adf098fbaff6e1412074314 |
| Snorkel/weak_labels.csv | f5416cc92968f7a4ed7316b0203a46cd7dd28cef3039fc1ccbc8e51752c46096 | eff71e03b98646f69f1865dcba77d0529a424f20eb2390f29dbcd4bdd75932b3 |

</details>
