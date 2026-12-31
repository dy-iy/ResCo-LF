# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1803 | 187 |
| LF 覆盖 | 4058 → 4954 | 679 → 762 |
| LF 新增 / 丢失覆盖 | 896 / 0 | 83 / 0 |
| 聚合输出 | 4058 → 4954 | 679 → 762 |
| 新增 / 丢失输出 | 896 / 0 | 83 / 0 |
| 预测变化样本 | 901 | 84 |
| 类别翻转 | 5 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 17 → 20 | 1 → 1 |
| 概率变化样本 | 3365 | 446 |
| 最大概率差的均值 | 0.002507 | 0.002031 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.26% | 46.32% |
| 全量 Macro-F1 | 47.12% | 51.58% |

验证集：修复 81 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_fake_testimonial_site_promo | 84 | 8 |
| lf_opinion_comparison_frame | 927 | 101 |
| lf_device_model_discussion | 549 | 48 |
| lf_personal_want_ownership | 381 | 41 |
| lf_product_capability_wonder | 19 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 63148110256f49f456007a398473a759ede6ca91b9c3cadbc6f03ec60fe987e9 | d383742147c91b4aafcae90f868e2080edefa86e91f7ac25e2b86a4304818a81 |
| results/lf_votes.csv | 5b258959c752a1c563a8eb358bb39bb463f8daf474a3e17cb08aa72b0150bb77 | ceb03993eec6a5f3577e125e14087adcee199599ecf137f89b89b719fbfbedc9 |
| Snorkel/weak_labels.csv | 8b18b2024e2fd7e5e9a4161776034016b95d232f3247e353edf12d65053bc518 | 59becc7a57aaab45b2014ee3f26841aaf6a5d04f65169a38fc60326185c91867 |

</details>
