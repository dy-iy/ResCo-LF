# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 35858 | 4531 |
| LF 覆盖 | 49969 → 63184 | 6139 → 7825 |
| LF 新增 / 丢失覆盖 | 13215 / 0 | 1686 / 0 |
| 聚合输出 | 48235 → 59885 | 5943 → 7451 |
| 新增 / 丢失输出 | 13433 / 1783 | 1711 / 203 |
| 预测变化样本 | 15219 | 1914 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2975 → 6463 | 317 → 708 |
| 概率变化样本 | 17652 | 2169 |
| 最大概率差的均值 | 0.116224 | 0.115945 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 45.20% | 55.64% |
| 全量 Macro-F1 | 60.41% | 68.15% |

验证集：修复 1401 · 退化 148 · 新增误标 310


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
| simple_vote/metrics.json | 85973471896fedfd6c09c22f9238d7d5f98997dd1ba93f4223413b405584b86e | 7730921a1a85d8438148f1e76b84609d6626c941b766570fb3208a60faa0f768 |
| results/lf_votes.csv | fb2b4148e38dab4557e8bd4130e78a5722e1097dfb10d247ede43fb506696521 | cef56600b74f855e94a760fc3774fe78fed0e3e7b105433fca3eb18a23dadde3 |
| simple_vote/weak_labels.csv | 669593d7828f03d3960dfdcd55f3660feff3f554078ca82e9ec3366675cb0a6b | 0dba6258020ab60e9a284e2d41ce97672c28919ef355a0ac882833a0e622ec7b |

</details>
