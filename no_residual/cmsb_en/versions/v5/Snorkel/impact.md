# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 129 | 24 |
| LF 覆盖 | 1123 → 1163 | 153 → 163 |
| LF 新增 / 丢失覆盖 | 40 / 0 | 11 / 1 |
| 聚合输出 | 1123 → 1163 | 153 → 163 |
| 新增 / 丢失输出 | 40 / 0 | 11 / 1 |
| 预测变化样本 | 56 | 12 |
| 类别翻转 | 16 | 0 |
| 投票未变但聚合预测变化 | 13 | 0 |
| LF 冲突 | 18 → 38 | 1 → 4 |
| 概率变化样本 | 1111 | 159 |
| 最大概率差的均值 | 0.030104 | 0.032406 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.62% | 53.08% |
| 全量 Macro-F1 | 61.68% | 64.66% |

验证集：修复 9 · 退化 0 · 新增误标 2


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
| Snorkel/metrics.json | a8a304b3b3c2e9d7f2e509005b3cc693ed9362a28105c9936b9b881427f74ca0 | 6c45f34b8a7d94b2919d48ba4655003d10561eff57ae511b07507ce9336dbaa6 |
| results/lf_votes.csv | b82fc456946d03b12d343b1e2d40f151e0c040a124cf167dbb2d5b71c443456b | 7eea6af88919d075a1a97c4611f8098b17a0ee2ad000bb748d83263243c2f19d |
| Snorkel/weak_labels.csv | 97ecc97195b73b957de9aec1d5ef4aeadaa1b6bc957536b905867dc3441d4230 | d85f5c4dec8409a6696e3da5c1900d2a4e4fb97abb5e913dd5ff63a5a2eba4c9 |

</details>
