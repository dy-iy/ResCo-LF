# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 8594 | 1290 |
| LF 覆盖 | 5290 → 9918 | 753 → 1458 |
| LF 新增 / 丢失覆盖 | 4656 / 28 | 708 / 3 |
| 聚合输出 | 5176 → 9414 | 742 → 1390 |
| 新增 / 丢失输出 | 4428 / 190 | 671 / 23 |
| 预测变化样本 | 4656 | 702 |
| 类别翻转 | 38 | 8 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 134 → 810 | 13 → 111 |
| 概率变化样本 | 4860 | 733 |
| 最大概率差的均值 | 0.185724 | 0.196976 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.47% | 72.68% |
| 全量 Macro-F1 | 50.67% | 76.10% |

验证集：修复 640 · 退化 14 · 新增误标 39


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 223 | 30 |
| lf_positive_tail_balance | 7420 | 1130 |
| lf_negative_net_sentiment | 779 | 109 |
| lf_negative_service_value | 919 | 132 |
| lf_negative_facility_issue | 699 | 98 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 73c696266386d4129dbbd66dcdcbd50bd626f3f3deb2bdb8cb3f44b4fb9b4e75 | 51d7a3fe94035f1f888f2aa3f6cca59f93f066b8554520ec915c43c461bea5a9 |
| results/lf_votes.csv | ce49a2c0762fa182b8eba090462014801616f184e40c44ba537f6428629fa789 | 61ddc05111fcbab624d5dbf22f5bc9e942a34f841c2925f204057104ed98397c |
| simple_vote/weak_labels.csv | 79da520d3400dffdf337abc79d5f9275f24b2815521116bbfbcad8900ed8d306 | a4bb36fc7aff8527bcb6b37c535089182882300d1a0f34d1d89efc0ee8c9e2db |

</details>
