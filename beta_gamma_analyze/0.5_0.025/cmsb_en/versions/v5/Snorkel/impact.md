# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 88 | 18 |
| LF 覆盖 | 566 → 616 | 77 → 91 |
| LF 新增 / 丢失覆盖 | 50 / 0 | 14 / 0 |
| 聚合输出 | 566 → 616 | 77 → 91 |
| 新增 / 丢失输出 | 50 / 0 | 14 / 0 |
| 预测变化样本 | 53 | 15 |
| 类别翻转 | 3 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 12 → 15 | 1 → 1 |
| 概率变化样本 | 542 | 86 |
| 最大概率差的均值 | 0.019686 | 0.032380 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.00% | 30.38% |
| 全量 Macro-F1 | 38.47% | 45.04% |

验证集：修复 14 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_sexist_gender_norm_policing | 54 | 10 |
| lf_new_nonsexist_equality_respect | 16 | 5 |
| lf_new_sexist_disclaimer_but | 15 | 2 |
| lf_new_sexist_double_standard | 3 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | e356325fe482ea79bcaa4c6f33b434b3f7e6a0cb7d1a883549e1aa0aae4cde00 | cdaa4cc746f412f84ca82505549c464451243abcd8095f56fcbb3f0a85454ebb |
| results/lf_votes.csv | 8970276619be91825b1d9aa31e441bc2a23b0a7777b76d73b171d6ab1ee61865 | 67a1f205f5922b1fdcfd057e9184f0abb18741a823c3147251a934f3936706a6 |
| Snorkel/weak_labels.csv | 3d0cb62b8f56b1d0be9355f81bbba499c3d86dd420921567a35f0adf6e5762e6 | 60c018647ec5f97ef73de10c009c1772c4f948bb229eca5621879dc158280ab2 |

</details>
