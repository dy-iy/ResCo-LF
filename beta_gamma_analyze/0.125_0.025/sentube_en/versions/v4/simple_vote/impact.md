# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1803 | 187 |
| LF 覆盖 | 4058 → 4954 | 679 → 762 |
| LF 新增 / 丢失覆盖 | 896 / 0 | 83 / 0 |
| 聚合输出 | 4047 → 4941 | 678 → 761 |
| 新增 / 丢失输出 | 897 / 3 | 83 / 0 |
| 预测变化样本 | 900 | 83 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 17 → 20 | 1 → 1 |
| 概率变化样本 | 904 | 83 |
| 最大概率差的均值 | 0.039747 | 0.025905 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 42.26% | 47.44% |
| 全量 Macro-F1 | 72.45% | 77.70% |

验证集：修复 83 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | 6136f2105a21c8ba6884c8b7ea758b81b376bf234df844a7ebafc76c7740e17c | e43c0d2456795c03de8f4ed85c44768c44ef90dbd1f6f3bc8e8cbf05ec4cb64c |
| results/lf_votes.csv | 5b258959c752a1c563a8eb358bb39bb463f8daf474a3e17cb08aa72b0150bb77 | ceb03993eec6a5f3577e125e14087adcee199599ecf137f89b89b719fbfbedc9 |
| simple_vote/weak_labels.csv | a1bd139a8f03f0a7fa38cd7a1ae96d812fc2bd2d7dd326499375c07f7c473409 | 657288391201ab7230f34770193ad19d7c190c29b9b78832adca00aeed8c89a5 |

</details>
