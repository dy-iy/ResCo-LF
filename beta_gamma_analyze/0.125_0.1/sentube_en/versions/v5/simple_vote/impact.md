# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1320 | 173 |
| LF 覆盖 | 5665 → 6274 | 860 → 920 |
| LF 新增 / 丢失覆盖 | 609 / 0 | 60 / 0 |
| 聚合输出 | 5653 → 6255 | 860 → 920 |
| 新增 / 丢失输出 | 610 / 8 | 60 / 0 |
| 预测变化样本 | 618 | 60 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 48 → 56 | 2 → 4 |
| 概率变化样本 | 618 | 62 |
| 最大概率差的均值 | 0.027275 | 0.019091 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 53.68% | 57.43% |
| 全量 Macro-F1 | 83.76% | 85.36% |

验证集：修复 60 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_reasoning_comment_long | 808 | 93 |
| lf_positive_enthusiasm_no_spam | 399 | 54 |
| lf_vehicle_comparative_context | 160 | 37 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | adda822c88955d69f6284aeb1b0505f2a6ce410864fdcf672ab34e87ba64d42d | c8c6e53467d776d16a7d352e7d123f7c9c86396261af60d70cc156e07b63a288 |
| results/lf_votes.csv | dd3bbe064a2b4f277773bf6a5be0ddaaf5591d7cb2f4651e82363b43aecf77ab | 131db489ff32055c15a8641d1ffb123daeada62e8639cc25d3d623d1241dbe2e |
| simple_vote/weak_labels.csv | 92f0924614e940e66f3477d1e3e4ca71c2721e31d04d830f9eb8e2a5d40d68ab | 3b499e28c9fa807c8e109ed40000beed54c0e5f8cb0eb493e1a7ce9df7830f4c |

</details>
