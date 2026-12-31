# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 989 | 161 |
| LF 覆盖 | 4669 → 4343 | 710 → 657 |
| LF 新增 / 丢失覆盖 | 220 / 546 | 36 / 89 |
| 聚合输出 | 4669 → 4343 | 710 → 657 |
| 新增 / 丢失输出 | 220 / 546 | 36 / 89 |
| 预测变化样本 | 788 | 131 |
| 类别翻转 | 22 | 6 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 64 → 91 | 7 → 7 |
| 概率变化样本 | 4886 | 746 |
| 最大概率差的均值 | 0.021355 | 0.022964 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.60% | 28.70% |
| 全量 Macro-F1 | 39.69% | 39.13% |

验证集：修复 21 · 退化 59 · 新增误标 21


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_not_sexist_general_profanity_no_slur | 633 | 98 |
| lf_new_sexist_manosphere_transactional | 222 | 32 |
| lf_new_sexist_universal_negative_stereotype | 151 | 31 |
| lf_new_not_sexist_first_person_negation | 16 | 6 |
| lf_not_sexist_url_gender_no_insult | 0 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | dd608e38ced011038b0b5126b626bc193c91f5a53e4827acdb0afe3c228b9f21 | d8a1c39a4eca714cc784550d28abc05e1d1b7df8fc4e8acb90b8be2e7b13d104 |
| results/lf_votes.csv | 7e99418c99c3046be1467ef300a35d07be3ff3c3300c70e86deabff8833b69af | c85fded2d991747edfe6c34f7f6f9990a531ddabce8a880dcaa33f39eb1c73b0 |
| Snorkel/weak_labels.csv | 737694d2110c300a066df1ad89f5abdbc91547c4d49ee71a1cc0bf190dc999e7 | b0763cc0c67fae11569806abbec5ac1f6249b5459a73cb83f72b0492f5bdad17 |

</details>
