# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 81 | 14 |
| LF 覆盖 | 637 → 677 | 89 → 101 |
| LF 新增 / 丢失覆盖 | 40 / 0 | 12 / 0 |
| 聚合输出 | 631 → 671 | 89 → 101 |
| 新增 / 丢失输出 | 41 / 1 | 12 / 0 |
| 预测变化样本 | 42 | 12 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 8 | 0 → 0 |
| 概率变化样本 | 42 | 12 |
| 最大概率差的均值 | 0.011337 | 0.023077 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.69% | 37.31% |
| 全量 Macro-F1 | 48.10% | 53.43% |

验证集：修复 12 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_sexist_female_ability_dismissal | 39 | 4 |
| lf_new_sexist_role_dna_phrase | 4 | 3 |
| lf_new_nonsexist_women_life_positive | 26 | 4 |
| lf_new_nonsexist_meta_sexism_critique | 4 | 2 |
| lf_new_sexist_gender_joke_format | 8 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 234d85e344994806748489b1f1cdd603f3543990b50c1e01ebe087fe8ef3746d | 3b4a605a104988e47c13e255fd8c570f952ba24e4f04d2da17768c1f766e3187 |
| results/lf_votes.csv | 1821c1c568f413b0539b6cacb318ef1c178e284039c34dea5c9b42ad6f6f0ec5 | 06195b16cec77539f85d208869f6c9347dc82b5b5731cc97adb6f30e9fec665a |
| simple_vote/weak_labels.csv | 21421421d9d9837695468935113a84bd1fa0bf7c918d543b824628c16008582a | 29f4e6d72e4817bc0a6b7403bfb2331fdc2846b0a8638fa5c86dc6e4f34d7557 |

</details>
