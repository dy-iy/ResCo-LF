# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 9429 | 1191 |
| LF 覆盖 | 13629 → 15198 | 1717 → 1896 |
| LF 新增 / 丢失覆盖 | 1569 / 0 | 179 / 0 |
| 聚合输出 | 13629 → 15198 | 1717 → 1896 |
| 新增 / 丢失输出 | 1569 / 0 | 179 / 0 |
| 预测变化样本 | 1766 | 198 |
| 类别翻转 | 197 | 19 |
| 投票未变但聚合预测变化 | 3 | 1 |
| LF 冲突 | 1173 → 1776 | 139 → 218 |
| 概率变化样本 | 8464 | 1031 |
| 最大概率差的均值 | 0.045736 | 0.042776 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 59.72% | 64.84% |
| 全量 Macro-F1 | 70.81% | 73.70% |

验证集：修复 139 · 退化 11 · 新增误标 59


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_flawed_but_endorsed_balance | 6708 | 843 |
| lf_neg_expectation_gap_balance | 2344 | 305 |
| lf_neg_tail_disqualifier_verdict | 725 | 92 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2aa44a3f2ec9bb6851433a098ee5759e5fce309bfc6de1951170841368525a85 | 2eac90de69f1d94962a1d552135618ddad3275ceda98d439bf4c2731ae41867a |
| results/lf_votes.csv | 6c2c96025cf88a5fe45e73220be0d2298c8b68134a48974d543de0aa6aa19fda | 31712a8bd99e32f2eab2d5f820176076dc288e5ff52c0f5d3a592a5e6bc1cecf |
| Snorkel/weak_labels.csv | f85716908fb8d309043a8ad17da3e85c9de65ebd65115e1decaf88a3906a92e2 | 726fa3f2da1b9c4c6486f98c5d19272af43095f3462b6238d18cf35cd65bdbe3 |

</details>
