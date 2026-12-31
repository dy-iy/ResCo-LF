# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 129 | 24 |
| LF 覆盖 | 1123 → 1163 | 153 → 163 |
| LF 新增 / 丢失覆盖 | 40 / 0 | 11 / 1 |
| 聚合输出 | 1106 → 1130 | 152 → 159 |
| 新增 / 丢失输出 | 40 / 16 | 11 / 4 |
| 预测变化样本 | 56 | 15 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 18 → 38 | 1 → 4 |
| 概率变化样本 | 60 | 15 |
| 最大概率差的均值 | 0.015972 | 0.028846 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 50.00% | 53.08% |
| 全量 Macro-F1 | 62.38% | 65.28% |

验证集：修复 9 · 退化 1 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_gendered_double_standard | 18 | 7 |
| lf_nonsexist_antisexism_counter | 59 | 9 |
| lf_sexist_role_competence_dismiss | 60 | 9 |
| lf_nonsexist_conversation | 0 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 3f120ad0b8beeec5f048eb9fa9ca963bb601d9e2e55c9e32f29d7fb83558b13b | cbb07206a507d6d0dc6bafde711cadcebe37f3ccca32ed32bfbf34f324ce38d5 |
| results/lf_votes.csv | b82fc456946d03b12d343b1e2d40f151e0c040a124cf167dbb2d5b71c443456b | 7eea6af88919d075a1a97c4611f8098b17a0ee2ad000bb748d83263243c2f19d |
| simple_vote/weak_labels.csv | b7e3992f00b1968459ea42e7f1f07166b5ec5bcda6a59c1911712176507d8156 | a714aca821e1ac6da26cef1d6670b838fdba66c598b504f6c1cbfafb23799012 |

</details>
