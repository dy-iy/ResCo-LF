# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1445 | 267 |
| LF 覆盖 | 6357 → 6891 | 912 → 1001 |
| LF 新增 / 丢失覆盖 | 537 / 3 | 90 / 1 |
| 聚合输出 | 6348 → 6881 | 911 → 1001 |
| 新增 / 丢失输出 | 537 / 4 | 91 / 1 |
| 预测变化样本 | 541 | 92 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 58 → 57 | 3 → 2 |
| 概率变化样本 | 542 | 92 |
| 最大概率差的均值 | 0.023902 | 0.028714 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.74% | 62.42% |
| 全量 Macro-F1 | 79.11% | 82.16% |

验证集：修复 91 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_vehicle_action_query_non_spam | 472 | 136 |
| lf_timestamp_nav_non_spam | 342 | 58 |
| lf_device_compare_non_spam | 308 | 27 |
| lf_auto_praise_non_spam | 533 | 81 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9de2b708626205edfa4a1259f447a3a59c1aa5c3d285e1e7749384babf1862e4 | 344967341e96bf84089cc67d92c3ac5e4577d4a98ce078f164ea24c9ac4db996 |
| results/lf_votes.csv | 934c76851ffaf6b344949507243ab2b7bb18cb59cf8460bfa4ee0ae4e984623c | 859f2d199853ed8aa0809689c71feec034cb1e607d726381c14c38e14b0b2f32 |
| simple_vote/weak_labels.csv | ba8c04f4ba773a2d3dc8d436af0d43c206b01c84615821f7209d148d931a8c47 | ff49484270247b0b4cf576e6cad0e74a8f8acf62f0779df0c849246545600d4e |

</details>
