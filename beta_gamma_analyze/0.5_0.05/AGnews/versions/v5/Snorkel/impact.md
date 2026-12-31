# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 35858 | 4531 |
| LF 覆盖 | 49969 → 63184 | 6139 → 7825 |
| LF 新增 / 丢失覆盖 | 13215 / 0 | 1686 / 0 |
| 聚合输出 | 49969 → 63184 | 6139 → 7825 |
| 新增 / 丢失输出 | 13215 / 0 | 1686 / 0 |
| 预测变化样本 | 14476 | 1844 |
| 类别翻转 | 1261 | 158 |
| 投票未变但聚合预测变化 | 161 | 5 |
| LF 冲突 | 2975 → 6463 | 317 → 708 |
| 概率变化样本 | 58359 | 7339 |
| 最大概率差的均值 | 0.166687 | 0.168690 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 46.08% | 57.33% |
| 全量 Macro-F1 | 60.91% | 68.95% |

验证集：修复 1434 · 退化 84 · 新增误标 401


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_team_context | 13900 | 2045 |
| lf_world_casualty_diplomacy | 6801 | 719 |
| lf_business_macro_survey | 5211 | 536 |
| lf_tech_science_digital | 10854 | 1313 |
| lf_business_trade_policy | 832 | 144 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b189cb2052584bc95814d5a1cc5eb1ae5ef8bd475a6068b8e2b04abeb10d0854 | 155d74f74dc2038bffddb1bccdac231d45639af4a1550e50dc91fe38908b57c6 |
| results/lf_votes.csv | fb2b4148e38dab4557e8bd4130e78a5722e1097dfb10d247ede43fb506696521 | cef56600b74f855e94a760fc3774fe78fed0e3e7b105433fca3eb18a23dadde3 |
| Snorkel/weak_labels.csv | 8c30a511e7973b1fc632e04fff8a4457d3eb74b22b192001b757295c47fc5501 | 18e4c37cde2b1407fbe0c4c6b2ded906f407cd6f566b67bc21c451ae65571e6a |

</details>
