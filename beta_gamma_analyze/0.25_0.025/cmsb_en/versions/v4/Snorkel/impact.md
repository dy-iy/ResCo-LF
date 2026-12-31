# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 40 | 13 |
| LF 覆盖 | 817 → 839 | 105 → 114 |
| LF 新增 / 丢失覆盖 | 22 / 0 | 9 / 0 |
| 聚合输出 | 817 → 839 | 105 → 114 |
| 新增 / 丢失输出 | 22 / 0 | 9 / 0 |
| 预测变化样本 | 22 | 9 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 18 → 19 | 2 → 2 |
| 概率变化样本 | 739 | 104 |
| 最大概率差的均值 | 0.005765 | 0.017176 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.69% | 34.23% |
| 全量 Macro-F1 | 43.90% | 45.59% |

验证集：修复 4 · 退化 0 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_not_attracted_female | 11 | 3 |
| lf_nonsexist_height_girl_question | 12 | 6 |
| lf_nonsexist_callout_sexism | 6 | 2 |
| lf_sexist_group_inferiority_explicit | 11 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 053bc337186348a997ab01ca250be049397d775ea7ed0180fd474faef6f86955 | 92778d0d7ab09fbf53b10ea82d6bfdc73ef715a7f1d65dc0910f487f6be4a77b |
| results/lf_votes.csv | 46b2e20dd326c2e71c67a3869b8fae76d9078fc8c0860d167d933f0ad448f98e | 7442cc8d7d95f3ddf9430aab58d8011d7837f2188f56581afcae1ac944d02448 |
| Snorkel/weak_labels.csv | 631a12097197a8b32ae028fc6decca894f93b4373108bbbe0adf9dcd7de0f061 | dd232aa4c21c047e96f0fcf3380e644aa3be79fd2186842bcb81314ce3b33b9d |

</details>
