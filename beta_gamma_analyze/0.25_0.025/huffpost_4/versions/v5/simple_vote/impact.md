# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1298 | 201 |
| LF 覆盖 | 4770 → 5402 | 699 → 798 |
| LF 新增 / 丢失覆盖 | 632 / 0 | 99 / 0 |
| 聚合输出 | 4665 → 5240 | 691 → 782 |
| 新增 / 丢失输出 | 640 / 65 | 100 / 9 |
| 预测变化样本 | 705 | 109 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 158 → 238 | 21 → 33 |
| 概率变化样本 | 729 | 115 |
| 最大概率差的均值 | 0.039116 | 0.042673 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 33.82% | 37.63% |
| 全量 Macro-F1 | 48.38% | 52.39% |

验证集：修复 78 · 退化 7 · 新增误标 22


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_foreign_geography | 296 | 29 |
| lf_biz_workplace_career | 465 | 82 |
| lf_scitech_nature_research | 348 | 53 |
| lf_biz_trade_policy | 166 | 32 |
| lf_world_leader_attack | 45 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d79f89810648509b6c35a9237c8feb505f3bdcab0cd8f30e125926731d75ae8b | 5b5a4b8a71b25855a77e9e842a3ddaf302207b5f1b15c110f16259941bc4b3f9 |
| results/lf_votes.csv | 5c783155dc837fa7821d4db21c356b7c13594ecad189688707a8ca28331a0986 | c65b048abcf2ec1fe727114082e49dacb7614e1d54d6e7ecab127756fc08dba0 |
| simple_vote/weak_labels.csv | 1fb8e4ab7cf7fc36e8bd80fc0f3eff7c985d2c85fb88dd09bab22ecf2150e695 | 07467e5056fbf12f72e7ec210b6e320ec6246beab7531e5231314ab49b4b6fde |

</details>
