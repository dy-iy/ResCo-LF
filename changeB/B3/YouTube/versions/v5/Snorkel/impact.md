# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 306 | 27 |
| LF 覆盖 | 1119 → 1152 | 99 → 106 |
| LF 新增 / 丢失覆盖 | 33 / 0 | 7 / 0 |
| 聚合输出 | 1119 → 1152 | 99 → 106 |
| 新增 / 丢失输出 | 33 / 0 | 7 / 0 |
| 预测变化样本 | 58 | 8 |
| 类别翻转 | 25 | 1 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 19 → 43 | 1 → 1 |
| 概率变化样本 | 971 | 94 |
| 最大概率差的均值 | 0.038085 | 0.046044 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.83% | 87.50% |
| 全量 Macro-F1 | 88.01% | 92.88% |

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
| Snorkel/metrics.json | 6c8a659aaba2350fccda14fe4f5019d5e922b3de3d944425c9f5eb7d11e52f60 | 5b2aebe898493be7f081545fc4b0052c8c23592167f7dfe04dec6d6f4f9d0f7c |
| results/lf_votes.csv | 5baea4acfca697bba82c983d05cd565a0f7cc176dfb915add180c9a84d25e5ed | 601a72a50126d748c5cfb8ae1f32cda6fc5e1b6433b6891e164df41ba23934e6 |
| Snorkel/weak_labels.csv | ce053d4211b76b1e309d1004d0b3f853bb8e1cf378c8342de99ee42590bd2ac9 | 2ed6b53251d11425b8e68651135a99ac3d6c676a447143910d99e750fd5d7730 |

</details>
