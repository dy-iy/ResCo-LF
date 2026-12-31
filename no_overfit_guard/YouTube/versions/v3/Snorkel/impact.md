# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 206 | 26 |
| LF 覆盖 | 898 → 979 | 79 → 91 |
| LF 新增 / 丢失覆盖 | 81 / 0 | 12 / 0 |
| 聚合输出 | 898 → 979 | 79 → 91 |
| 新增 / 丢失输出 | 81 / 0 | 12 / 0 |
| 预测变化样本 | 86 | 12 |
| 类别翻转 | 5 | 0 |
| 投票未变但聚合预测变化 | 5 | 0 |
| LF 冲突 | 8 → 17 | 1 → 1 |
| 概率变化样本 | 715 | 64 |
| 最大概率差的均值 | 0.022545 | 0.046737 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.00% | 70.00% |
| 全量 Macro-F1 | 72.24% | 79.47% |

验证集：修复 12 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_critical_reflective_ham | 53 | 8 |
| lf_imperative_subscribe | 72 | 3 |
| lf_solo_positive_ham | 25 | 8 |
| lf_link_engagement_bait | 26 | 2 |
| lf_like_request_bait | 45 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | c9a0c31bdb112291bf8c19819d4df2b18cc829219e75294b66dc745371cf6a78 | eff73dddeca3f832c1e92e343bf9786bbbeb4121937832ce0af8764af22895f5 |
| results/lf_votes.csv | 70faea0b285414228e26ce345077ddbbfbd9508e077b5d2e1391f18d207a1591 | 00988b7833e84ce13e550ddb13bc75b2694a838a76babfe946f3578f5b228d95 |
| Snorkel/weak_labels.csv | df7f3ebb9e16b393d424ff6b062d2edb53bacc853e23120409d347211dfc134b | 708f6933a7e62f2283e38bfc392494a3a2d81781a8225e9cef5797b328b3594d |

</details>
