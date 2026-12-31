# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 929 | 144 |
| LF 覆盖 | 3131 → 3583 | 399 → 469 |
| LF 新增 / 丢失覆盖 | 452 / 0 | 70 / 0 |
| 聚合输出 | 3070 → 3500 | 389 → 454 |
| 新增 / 丢失输出 | 456 / 26 | 71 / 6 |
| 预测变化样本 | 482 | 77 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 91 → 135 | 12 → 18 |
| 概率变化样本 | 506 | 77 |
| 最大概率差的均值 | 0.028526 | 0.035211 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.48% | 34.08% |
| 全量 Macro-F1 | 42.51% | 46.71% |

验证集：修复 52 · 退化 3 · 新增误标 19


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_worth_seeing | 2 | 1 |
| lf_positive_humane_insight | 801 | 125 |
| lf_negative_safe_or_superficial | 66 | 13 |
| lf_negative_episodic_or_unfocused | 58 | 5 |
| lf_negative_lacks_connection | 12 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 19dd3624428b08b5927d3cb99d5750894b04c4724a6b9f48d7de4e51c90ff124 | 4ed849651f31d94c8f95150f1046ba0b563d1b196a131e3acf1fb5cb71f1fcf2 |
| results/lf_votes.csv | 5f731b9b5a5d5f0b063635e18b08441f99a542603768676a6f96d897b1355a17 | 8334ec4459851f5fdd602ded9c3e772f0211d72a675708661193d34c2603aad5 |
| simple_vote/weak_labels.csv | 0e7caed84aa023e903c10701aa622de373b45545daf6b30fb04b65c40cdc4012 | bab4ef2f56d188d36f3b192629fd7579c975390cafda6d36f3eb58f4715d349b |

</details>
