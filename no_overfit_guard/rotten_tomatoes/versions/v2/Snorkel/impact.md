# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 2729 | 318 |
| LF 覆盖 | 717 → 2845 | 78 → 328 |
| LF 新增 / 丢失覆盖 | 2132 / 4 | 253 / 3 |
| 聚合输出 | 717 → 2845 | 78 → 328 |
| 新增 / 丢失输出 | 2132 / 4 | 253 / 3 |
| 预测变化样本 | 2150 | 258 |
| 类别翻转 | 14 | 2 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 8 → 24 | 0 → 4 |
| 概率变化样本 | 2849 | 331 |
| 最大概率差的均值 | 0.142968 | 0.132986 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.82% | 24.51% |
| 全量 Macro-F1 | 10.85% | 37.14% |

验证集：修复 200 · 退化 1 · 新增误标 55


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
| Snorkel/metrics.json | abd37af5cb84e3e0ddd07a4bbb46568277b5474041eb2c2189c9bcaa71bae320 | ae95859338e37e02cb1b08828faeb222c762d61697b47ab08710c4928e1a2c09 |
| results/lf_votes.csv | b4a1a8ed7be25a660818774da8ceffb544deaca7e0d82b69ffa73bf20d24eb3d | 92214d3a273722cd482982049674996101d3a5a5309cb988c8001af0002ac19e |
| Snorkel/weak_labels.csv | 73c69ec994fb024f3d0b8f5c808b290621efd92b53dede9c580ef19f2a7e7040 | fc27e9274b46eee84a6901a3d13940f4aa281c6dc3c450f06b694718caf1260c |

</details>
