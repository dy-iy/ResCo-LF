# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 18864 | 2421 |
| LF 覆盖 | 13941 → 21454 | 1783 → 2743 |
| LF 新增 / 丢失覆盖 | 7513 / 0 | 960 / 0 |
| 聚合输出 | 13941 → 21454 | 1783 → 2743 |
| 新增 / 丢失输出 | 7513 / 0 | 960 / 0 |
| 预测变化样本 | 8143 | 1048 |
| 类别翻转 | 630 | 88 |
| 投票未变但聚合预测变化 | 17 | 2 |
| LF 冲突 | 574 → 2832 | 70 → 354 |
| 概率变化样本 | 19710 | 2451 |
| 最大概率差的均值 | 0.128733 | 0.131467 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.50% | 60.05% |
| 全量 Macro-F1 | 55.40% | 68.11% |

验证集：修复 760 · 退化 55 · 新增误标 288


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_mild_underwhelm | 3583 | 455 |
| lf_pos_short_superlative | 1580 | 222 |
| lf_neg_service_narrative | 3394 | 396 |
| lf_pos_tail_glow | 12803 | 1667 |
| lf_neg_tail_contrast | 1938 | 239 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6e72348bef6afa2a4d71d2d87d9733d3e53f52da1dccf8c9f96b3208239c543e | 8a58a66ba83d283fdbf22b1404702e03482e78f799c3f78eff4df11fd872b6a7 |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | d1c5eaab8ff26aeb3c99af15f45cdb8e08d43a001ded209224e0a1049e1f441c |
| Snorkel/weak_labels.csv | 16feff5140b03bb5a1398259e2bc00afe24abf777b6e7801a411a0e06715a589 | ecea9991437ca6e99bcc0b904ce707fa239d5eaa332ba9a9fa790fc3d51a4541 |

</details>
