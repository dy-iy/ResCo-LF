# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 117 | 27 |
| LF 覆盖 | 668 → 688 | 88 → 96 |
| LF 新增 / 丢失覆盖 | 41 / 21 | 14 / 6 |
| 聚合输出 | 660 → 682 | 88 → 96 |
| 新增 / 丢失输出 | 43 / 21 | 14 / 6 |
| 预测变化样本 | 64 | 20 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 9 | 0 → 0 |
| 概率变化样本 | 66 | 20 |
| 最大概率差的均值 | 0.017736 | 0.038462 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 31.15% | 35.77% |
| 全量 Macro-F1 | 44.87% | 50.98% |

验证集：修复 13 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_show_hashtag | 22 | 4 |
| lf_new_nonsexist_gender_maxim | 1 | 2 |
| lf_new_sexist_role_dismissal | 12 | 5 |
| lf_new_sexist_norm_prohibition | 9 | 5 |
| lf_new_nonsexist_women_advocacy | 71 | 10 |
| lf_new_nonsexist_sexism_callout | 5 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1d4a45d165ea1725e9b5502a166248f33a51abf1cb3527c093fee725a70310a0 | 9967dace13404e0328a227e87032af186b04f925bef3bf943ec3974559d28bfb |
| results/lf_votes.csv | 8ef2f1a640a1401eebd029e1a3818e60cd75695519bdc81bbf5341d7d0d41aac | 30710fc9972b28e38a2ca71a477239aac76984177dad970c28a86c1c74ec83ad |
| simple_vote/weak_labels.csv | 113692db1d8733e845fa0036149e6e7fbc784580dca99c2add908be650006f57 | a343aa44dedb84f648bf503bfc985f090d4e42e6b2eb0f6aa32786170aa34465 |

</details>
