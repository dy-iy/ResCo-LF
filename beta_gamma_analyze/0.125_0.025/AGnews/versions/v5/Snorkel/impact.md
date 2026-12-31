# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 7589 | 1037 |
| LF 覆盖 | 52700 → 53932 | 6512 → 6811 |
| LF 新增 / 丢失覆盖 | 2012 / 780 | 388 / 89 |
| 聚合输出 | 52700 → 53932 | 6512 → 6811 |
| 新增 / 丢失输出 | 2012 / 780 | 388 / 89 |
| 预测变化样本 | 3294 | 537 |
| 类别翻转 | 502 | 60 |
| 投票未变但聚合预测变化 | 50 | 2 |
| LF 冲突 | 3699 → 3424 | 356 → 340 |
| 概率变化样本 | 48116 | 6167 |
| 最大概率差的均值 | 0.033687 | 0.039201 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 48.48% | 50.63% |
| 全量 Macro-F1 | 62.89% | 64.56% |

验证集：修复 329 · 退化 70 · 新增误标 117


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
| Snorkel/metrics.json | 0de905e2fdf29bec163594fd85eccb7e6358b4efbf3107c99162582840ea1ee8 | 6b420cb655a9385f2ac0f868a18d3a704ee564193da97860af7b205352f3d088 |
| results/lf_votes.csv | 1ec73a5adb35a81acf06a8e7c0b7a21f19ff0488f2f38d0434b56c1c62de91bc | 42b1172887332de3b50ed9a878cccd49a7ddc9e282c4421d99e430bbe203cc29 |
| Snorkel/weak_labels.csv | 4b6669690c2ce8693ae880e481fdc2a518e23f330367df7b74e490888228c65f | 557ced91f45befc16601e19aea0ab56ee4eef00d14533f55b1e4f6b31fc69f9c |

</details>
