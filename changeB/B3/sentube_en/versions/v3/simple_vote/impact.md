# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 719 | 119 |
| LF 覆盖 | 1745 → 2237 | 283 → 352 |
| LF 新增 / 丢失覆盖 | 498 / 6 | 71 / 2 |
| 聚合输出 | 1741 → 2232 | 280 → 350 |
| 新增 / 丢失输出 | 500 / 9 | 72 / 2 |
| 预测变化样本 | 509 | 74 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 38 → 40 | 4 → 3 |
| 概率变化样本 | 512 | 74 |
| 最大概率差的均值 | 0.022484 | 0.023096 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 17.29% | 21.79% |
| 全量 Macro-F1 | 50.64% | 61.13% |

验证集：修复 72 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_feature_question | 8 | 3 |
| lf_obfuscated_link_lure | 55 | 11 |
| lf_informal_banter_reaction | 657 | 106 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | b6f5ca57388cd4bdd2754501b16e4b1b0f4277ed11ca173945dec0dfcc031288 | c35b77e31c259ff1cdce4185ca107d76ced9cfabb5f5b6d8a15cae04b88bfbfe |
| results/lf_votes.csv | 96ae6f32b372befb7387943c83cd86a95e31ce90981e3c03d01d6a92aa1306f5 | 5a93399f6793c0aaed1a8097d2569959f9b65ca186e8e7ac847ed2fb2de7c655 |
| simple_vote/weak_labels.csv | c2d5cb59a75666a7165b391b909daf10b276ba9f26f41136f4db011b65b8a942 | 9129e4309f08e8d4c7e30baadc0621b0598698601b704226d64299ea429f89bc |

</details>
