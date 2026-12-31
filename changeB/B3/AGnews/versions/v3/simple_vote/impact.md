# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 19893 | 2510 |
| LF 覆盖 | 33640 → 44833 | 3988 → 5624 |
| LF 新增 / 丢失覆盖 | 11193 / 0 | 1636 / 0 |
| 聚合输出 | 32745 → 43547 | 3894 → 5467 |
| 新增 / 丢失输出 | 11541 / 739 | 1653 / 80 |
| 预测变化样本 | 12280 | 1733 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 989 → 1809 | 103 → 189 |
| 概率变化样本 | 12441 | 1746 |
| 最大概率差的均值 | 0.092063 | 0.105924 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.67% | 41.21% |
| 全量 Macro-F1 | 42.58% | 55.31% |

验证集：修复 1540 · 退化 35 · 新增误标 113


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_team_league | 8179 | 1326 |
| lf_business_finance_signals | 7687 | 710 |
| lf_world_disaster_detention | 4115 | 480 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9a43eea6fbe8c36205ce3602b857b8a8e64ed9376b7056971d950a780c955a2f | 05fc0538931a8a4a8ea30eb9f43fdde9d54eeb2765159ddff057cadaf20eb028 |
| results/lf_votes.csv | bae4e93fdc72f92fbe10dda463bea68d274ed06c8962fe5361d798a5426305d6 | ff050b85a04ff038c50b126ad2e93f88ec1970946d8b1073eaf54a9a7b88be8b |
| simple_vote/weak_labels.csv | 4c86992633fdb66dde51ff8efab6e2a441f931a8b231f5afbf3e6e535cd363c4 | a50ebd252d57e09aeb6ceeb341fbc6c96d4ba464c782b31061ff5c40a7cf1028 |

</details>
