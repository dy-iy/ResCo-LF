# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1276 | 197 |
| LF 覆盖 | 11123 → 11012 | 1626 → 1618 |
| LF 新增 / 丢失覆盖 | 139 / 250 | 25 / 33 |
| 聚合输出 | 11123 → 11012 | 1626 → 1618 |
| 新增 / 丢失输出 | 139 / 250 | 25 / 33 |
| 预测变化样本 | 542 | 72 |
| 类别翻转 | 153 | 14 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 909 → 773 | 130 → 114 |
| 概率变化样本 | 8093 | 1205 |
| 最大概率差的均值 | 0.026884 | 0.027408 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 82.57% | 81.58% |
| 全量 Macro-F1 | 80.91% | 80.96% |

验证集：修复 17 · 退化 35 · 新增误标 22


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 607 | 83 |
| lf_neg_service_billing_lex_net | 499 | 89 |
| lf_neg_mediocre_underwhelming_net | 245 | 37 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b3264850d8bf06cc481253931f1143dd292766f3bdf1d99460c3095557243e45 | 7be6baa10ad8475f37e984d410f8839fbf03bfd8fd2e312dffd2ceeb81a9ad61 |
| results/lf_votes.csv | 742727a9b0c62c2e79a42ecbd167754a65dd2b0dc2494e3bcc6765b89ec2c221 | ca729ecbda9dc2ff4294f597a399d3a678738b3ceb52d3fb34343eb348c858d4 |
| Snorkel/weak_labels.csv | 06e45365b7bdb4a7762397780d372b8c0d0d98b23f7d19e1ad227675c48b86e9 | 4cab4f5f919802a15d0d6eed4443d04c5647e8eccdcc3a9508129fc8627ffa96 |

</details>
