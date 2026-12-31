# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 17555 | 2089 |
| LF 覆盖 | 46775 → 52700 | 5764 → 6512 |
| LF 新增 / 丢失覆盖 | 5925 / 0 | 748 / 0 |
| 聚合输出 | 46775 → 52700 | 5764 → 6512 |
| 新增 / 丢失输出 | 5925 / 0 | 748 / 0 |
| 预测变化样本 | 7743 | 918 |
| 类别翻转 | 1818 | 170 |
| 投票未变但聚合预测变化 | 407 | 40 |
| LF 冲突 | 2620 → 3699 | 252 → 356 |
| 概率变化样本 | 52700 | 6512 |
| 最大概率差的均值 | 0.105864 | 0.106248 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 42.83% | 48.48% |
| 全量 Macro-F1 | 57.68% | 62.89% |

验证集：修复 757 · 退化 80 · 新增误标 157


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_league_context | 3681 | 633 |
| lf_tech_digital_media_context | 4483 | 571 |
| lf_biz_money_signal_guard | 6431 | 668 |
| lf_biz_market_flow | 4240 | 359 |
| lf_biz_corp_finance_context | 4468 | 423 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | fa45f0c703d0b73af72779275510340476c234c99f4ab479bfbb7ecec426fe81 | 0de905e2fdf29bec163594fd85eccb7e6358b4efbf3107c99162582840ea1ee8 |
| results/lf_votes.csv | 37f12d0a1870a5d2d99640aac648a45ba9ca4ad21761ced46ca25e959af27599 | 1ec73a5adb35a81acf06a8e7c0b7a21f19ff0488f2f38d0434b56c1c62de91bc |
| Snorkel/weak_labels.csv | 79d61e69c706d71d64530d4750ccaa6efa2d6c129f04b656895ba662dc92c2a6 | 4b6669690c2ce8693ae880e481fdc2a518e23f330367df7b74e490888228c65f |

</details>
