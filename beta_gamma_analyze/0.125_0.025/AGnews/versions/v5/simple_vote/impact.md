# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 7589 | 1037 |
| LF 覆盖 | 52700 → 53932 | 6512 → 6811 |
| LF 新增 / 丢失覆盖 | 2012 / 780 | 388 / 89 |
| 聚合输出 | 50940 → 52335 | 6317 → 6630 |
| 新增 / 丢失输出 | 2496 / 1101 | 439 / 126 |
| 预测变化样本 | 3599 | 566 |
| 类别翻转 | 2 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3699 → 3424 | 356 → 340 |
| 概率变化样本 | 4072 | 614 |
| 最大概率差的均值 | 0.026668 | 0.034086 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 47.70% | 50.44% |
| 全量 Macro-F1 | 62.48% | 64.94% |

验证集：修复 399 · 退化 70 · 新增误标 41


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_corporate_action | 2777 | 343 |
| lf_sports_offfield_discipline | 716 | 179 |
| lf_world_diplomacy_institutions | 3207 | 393 |
| lf_biz_trade_regulation | 395 | 97 |
| lf_biz_labor_restructuring | 548 | 31 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4cb416fe7f2cd081e4d2da891c2cec8514f418c59af2ce3efa9a21f85a34c781 | 76335578f2852ec7701e3cb113acf3f96fd0703a322aee0fd7a26b9e435d5f23 |
| results/lf_votes.csv | 1ec73a5adb35a81acf06a8e7c0b7a21f19ff0488f2f38d0434b56c1c62de91bc | 42b1172887332de3b50ed9a878cccd49a7ddc9e282c4421d99e430bbe203cc29 |
| simple_vote/weak_labels.csv | 9a8cba3f7684da5f327baf8e3d3fdde7976c00e382af96f9cb4c668afed725c3 | 7acc061848263e045fabb91f2cb5e5b4296ed5219aa6d66611f128ac74383f6a |

</details>
