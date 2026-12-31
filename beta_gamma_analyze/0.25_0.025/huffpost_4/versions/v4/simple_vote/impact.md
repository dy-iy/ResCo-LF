# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 894 | 128 |
| LF 覆盖 | 4426 → 4770 | 654 → 699 |
| LF 新增 / 丢失覆盖 | 359 / 15 | 49 / 4 |
| 聚合输出 | 4319 → 4665 | 645 → 691 |
| 新增 / 丢失输出 | 386 / 40 | 52 / 6 |
| 预测变化样本 | 426 | 58 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 133 → 158 | 13 → 21 |
| 概率变化样本 | 437 | 64 |
| 最大概率差的均值 | 0.022987 | 0.023215 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 31.56% | 33.82% |
| 全量 Macro-F1 | 45.86% | 48.38% |

验证集：修复 43 · 退化 1 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_play | 24 | 4 |
| lf_scitech_platform_digital | 512 | 73 |
| lf_business_labor_wages | 211 | 38 |
| lf_world_disaster_wire | 69 | 6 |
| lf_business_personal_finance | 86 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 38cfe65ed688eda0999114223d4b3442a07bfbddc45a26a47ad418e0546aeef1 | d79f89810648509b6c35a9237c8feb505f3bdcab0cd8f30e125926731d75ae8b |
| results/lf_votes.csv | 70fdfc114f04004ec5abd155d103f51ca9ccdf8f4a1d7db6af5cac34073d5961 | 5c783155dc837fa7821d4db21c356b7c13594ecad189688707a8ca28331a0986 |
| simple_vote/weak_labels.csv | 38c1cfa6ed285c6719348e6afc6d00ba7b60550514f26f5d89f2b90532d6af3c | 1fb8e4ab7cf7fc36e8bd80fc0f3eff7c985d2c85fb88dd09bab22ecf2150e695 |

</details>
