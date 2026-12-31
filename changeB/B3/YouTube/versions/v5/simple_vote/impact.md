# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 306 | 27 |
| LF 覆盖 | 1119 → 1152 | 99 → 106 |
| LF 新增 / 丢失覆盖 | 33 / 0 | 7 / 0 |
| 聚合输出 | 1102 → 1116 | 98 → 106 |
| 新增 / 丢失输出 | 34 / 20 | 8 / 0 |
| 预测变化样本 | 54 | 8 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 19 → 43 | 1 → 1 |
| 概率变化样本 | 58 | 8 |
| 最大概率差的均值 | 0.016607 | 0.030556 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.83% | 87.50% |
| 全量 Macro-F1 | 88.39% | 92.88% |

验证集：修复 8 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_promo_cta_density_spam | 255 | 20 |
| lf_shortlink_redirect_spam | 7 | 2 |
| lf_priced_product_ad_spam | 49 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8f33a0a7133ae8b1fb3e8d527a17d0615d7866f9ea43a0d4de284ae63f1e9ba5 | 150e93f6b342b924686557dfb5889f992772a251fc724931de492f6a73a73757 |
| results/lf_votes.csv | 5baea4acfca697bba82c983d05cd565a0f7cc176dfb915add180c9a84d25e5ed | 601a72a50126d748c5cfb8ae1f32cda6fc5e1b6433b6891e164df41ba23934e6 |
| simple_vote/weak_labels.csv | 05f2efa237bceb60cadfa9da5ef1ebb6e5503144d2e11ff0f2510f7e3211d769 | 07c23e1f8b3b8f4962042a1b31e9e931190c43e6031c92a08affb4e18965fc51 |

</details>
