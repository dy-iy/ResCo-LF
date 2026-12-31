# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 44 | 10 |
| LF 覆盖 | 559 → 566 | 73 → 77 |
| LF 新增 / 丢失覆盖 | 10 / 3 | 6 / 2 |
| 聚合输出 | 559 → 566 | 73 → 77 |
| 新增 / 丢失输出 | 10 / 3 | 6 / 2 |
| 预测变化样本 | 14 | 8 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 10 → 12 | 1 → 1 |
| 概率变化样本 | 516 | 75 |
| 最大概率差的均值 | 0.006701 | 0.013788 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 22.69% | 25.00% |
| 全量 Macro-F1 | 35.13% | 38.47% |

验证集：修复 6 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_disclaimer | 4 | 2 |
| lf_new_sexist_access_exclusion | 24 | 4 |
| lf_new_sexist_role_discomfort | 13 | 2 |
| lf_new_sexist_essentialist_trait | 4 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 9bfecd725da9872019a29fbea3f7a827657d9da66d816386306ef71efe4ca520 | e356325fe482ea79bcaa4c6f33b434b3f7e6a0cb7d1a883549e1aa0aae4cde00 |
| results/lf_votes.csv | 6bd58bdbf9ecfab9a12ea97c8c07b15e6a29411039c1715e79425c8b8e1a9413 | 8970276619be91825b1d9aa31e441bc2a23b0a7777b76d73b171d6ab1ee61865 |
| Snorkel/weak_labels.csv | 2677d033210ed20309a18da0b1ae15a2029ea4a93dcddc532f64122411aee349 | 3d0cb62b8f56b1d0be9355f81bbba499c3d86dd420921567a35f0adf6e5762e6 |

</details>
