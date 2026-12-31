# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1452 | 294 |
| LF 覆盖 | 4259 → 5061 | 521 → 698 |
| LF 新增 / 丢失覆盖 | 804 / 2 | 179 / 2 |
| 聚合输出 | 4249 → 5053 | 521 → 698 |
| 新增 / 丢失输出 | 806 / 2 | 179 / 2 |
| 预测变化样本 | 808 | 181 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 46 | 2 → 2 |
| 概率变化样本 | 808 | 181 |
| 最大概率差的均值 | 0.035699 | 0.056492 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.33% | 43.51% |
| 全量 Macro-F1 | 68.07% | 75.66% |

验证集：修复 179 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | 580a7fa6cf03edd017282ab83c4a6daa5cffd6a55b21a26697435367d96a9428 | a8ee4153284643d915a814968246998fce1f22fe65ada5f397be029482fa7423 |
| results/lf_votes.csv | c6cc2804dadbd697449c1c8494bd1358f37c669b588eac5e2aa0794f5c873144 | 9a4ae9b363b8aef0016d3c12ca17ed55cf75ed21680be6fb0ebcded13ade7464 |
| simple_vote/weak_labels.csv | 3c228bf8022b8355e0f078954bba5bb90177941de7b3594f1fed7e92c5824c7e | 926039fce417294642f8920dbf4f59c5f16b9f707692f9b6d247d32ecafc064c |

</details>
