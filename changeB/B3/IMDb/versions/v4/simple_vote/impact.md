# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 4764 | 609 |
| LF 覆盖 | 13282 → 13629 | 1675 → 1717 |
| LF 新增 / 丢失覆盖 | 676 / 329 | 76 / 34 |
| 聚合输出 | 12540 → 13010 | 1584 → 1639 |
| 新增 / 丢失输出 | 1004 / 534 | 115 / 60 |
| 预测变化样本 | 1556 | 179 |
| 类别翻转 | 18 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1309 → 1173 | 166 → 139 |
| 概率变化样本 | 1844 | 220 |
| 最大概率差的均值 | 0.039018 | 0.037036 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.84% | 58.08% |
| 全量 Macro-F1 | 68.36% | 70.16% |

验证集：修复 89 · 退化 33 · 新增误标 30


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_net_tail | 1121 | 158 |
| lf_pos_mild_endorsement_balance | 2499 | 314 |
| lf_neg_engagement_failure | 1419 | 186 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 3a0f73903a4dd1fab9e6e45d3427088beb98f7094a4e5f8a0e495fea32d487f9 | 31b6578ec3a6e381cc2bb61f5dfa2776af6ec2dbd5bdc572b73a1a1f1f5c6569 |
| results/lf_votes.csv | 6044c2a75ff7d80f5c479ae2590d445a9a790cf8ba6b0ff3e8ee8afcd7bf6e2f | 6c2c96025cf88a5fe45e73220be0d2298c8b68134a48974d543de0aa6aa19fda |
| simple_vote/weak_labels.csv | 5cc9e02761d3639e4af5b1a02b15080ac00edd59c072fc84ce696804c642caba | 610d3f9f48c0be690fa959f7e75155d30d4c8e034d993885222eee30336497dc |

</details>
