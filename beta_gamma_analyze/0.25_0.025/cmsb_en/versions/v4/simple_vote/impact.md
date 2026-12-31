# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 40 | 13 |
| LF 覆盖 | 817 → 839 | 105 → 114 |
| LF 新增 / 丢失覆盖 | 22 / 0 | 9 / 0 |
| 聚合输出 | 799 → 820 | 104 → 113 |
| 新增 / 丢失输出 | 22 / 1 | 9 / 0 |
| 预测变化样本 | 23 | 9 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 18 → 19 | 2 → 2 |
| 概率变化样本 | 23 | 9 |
| 最大概率差的均值 | 0.006308 | 0.017308 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.69% | 36.15% |
| 全量 Macro-F1 | 43.74% | 47.61% |

验证集：修复 9 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | f881d43035595abd0e6e31c04bb83928575d63066647edadb5c42e2b3c4dab15 | b6dc2c0b0c3e8a050a4189180f5233fd0c362789ff7d51d10c8d88d578e0aed7 |
| results/lf_votes.csv | 46b2e20dd326c2e71c67a3869b8fae76d9078fc8c0860d167d933f0ad448f98e | 7442cc8d7d95f3ddf9430aab58d8011d7837f2188f56581afcae1ac944d02448 |
| simple_vote/weak_labels.csv | f8af4e88471f63f4de7063b5f81e62aafdcdf15ee31b10119f04211ae025f904 | d45e9443326033fc309e99ed4f8998cefa5cb56f0f9f081d9a467cd17c77fc2d |

</details>
