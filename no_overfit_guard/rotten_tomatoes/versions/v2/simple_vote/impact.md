# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 2729 | 318 |
| LF 覆盖 | 717 → 2845 | 78 → 328 |
| LF 新增 / 丢失覆盖 | 2132 / 4 | 253 / 3 |
| 聚合输出 | 709 → 2828 | 78 → 325 |
| 新增 / 丢失输出 | 2133 / 14 | 252 / 5 |
| 预测变化样本 | 2148 | 257 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 24 | 0 → 4 |
| 概率变化样本 | 2151 | 258 |
| 最大概率差的均值 | 0.125977 | 0.120970 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.82% | 24.32% |
| 全量 Macro-F1 | 10.85% | 36.94% |

验证集：修复 198 · 退化 1 · 新增误标 54


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 11 | 4 |
| lf_lb_positive_praise_net | 1541 | 178 |
| lf_lb_negative_pan_net | 1009 | 117 |
| lf_struct_contrast_flip_balance | 392 | 36 |
| lf_pat_positive_strong_endorse | 161 | 25 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 28f19297a17e90b87b6f67a4243977d63f3f3f0f7c29e880e607fccfb47c562b | cf6ebf329ef2e50b2b07d2fbe8c18f02aaf4dc5e8758d29c94d60b0d03c27e26 |
| results/lf_votes.csv | b4a1a8ed7be25a660818774da8ceffb544deaca7e0d82b69ffa73bf20d24eb3d | 92214d3a273722cd482982049674996101d3a5a5309cb988c8001af0002ac19e |
| simple_vote/weak_labels.csv | bff0e27506a3b336e92e68427d29e74afea879853cc33b788068daa957653e50 | 324f0ee6d5ec7169e6a9faac3c82ce913d9aefc812ce20f5cbc8344b95bc5279 |

</details>
