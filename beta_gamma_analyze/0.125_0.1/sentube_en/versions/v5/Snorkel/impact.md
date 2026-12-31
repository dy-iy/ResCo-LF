# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1320 | 173 |
| LF 覆盖 | 5665 → 6274 | 860 → 920 |
| LF 新增 / 丢失覆盖 | 609 / 0 | 60 / 0 |
| 聚合输出 | 5665 → 6274 | 860 → 920 |
| 新增 / 丢失输出 | 609 / 0 | 60 / 0 |
| 预测变化样本 | 612 | 61 |
| 类别翻转 | 3 | 1 |
| 投票未变但聚合预测变化 | 3 | 0 |
| LF 冲突 | 48 → 56 | 2 → 4 |
| 概率变化样本 | 5287 | 801 |
| 最大概率差的均值 | 0.001609 | 0.001518 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 52.56% | 56.24% |
| 全量 Macro-F1 | 63.19% | 63.15% |

验证集：修复 60 · 退化 1 · 新增误标 1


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
| Snorkel/metrics.json | 9a51ce8d29c0323fd5b6dddd203fb2a800d4dcc8d1cc25baebb7e8cd7241d439 | 81a56de8ee06b44dc3c74c35a83279a1ab00e9a2904b43a71a2f0bd491d7210d |
| results/lf_votes.csv | dd3bbe064a2b4f277773bf6a5be0ddaaf5591d7cb2f4651e82363b43aecf77ab | 131db489ff32055c15a8641d1ffb123daeada62e8639cc25d3d623d1241dbe2e |
| Snorkel/weak_labels.csv | 4c86387db97736e4679d3d97e527bba386c1e16575992db36c28aeafa9b8832e | 82d99943ea945f2f73374a2ef9ec22f9a7561d4859dd22f02c3f7a0c093c1fe0 |

</details>
