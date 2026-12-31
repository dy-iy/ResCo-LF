# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 989 | 161 |
| LF 覆盖 | 4669 → 4343 | 710 → 657 |
| LF 新增 / 丢失覆盖 | 220 / 546 | 36 / 89 |
| 聚合输出 | 4614 → 4264 | 703 → 651 |
| 新增 / 丢失输出 | 242 / 592 | 41 / 93 |
| 预测变化样本 | 855 | 139 |
| 类别翻转 | 21 | 5 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 64 → 91 | 7 → 7 |
| 概率变化样本 | 862 | 139 |
| 最大概率差的均值 | 0.031315 | 0.035833 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 31.00% | 29.40% |
| 全量 Macro-F1 | 41.58% | 42.83% |

验证集：修复 31 · 退化 63 · 新增误标 15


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
| simple_vote/metrics.json | 298c25ff5052d4d7a955f251c2e2abde0aa325f583fa80ed56944f10ec3e5f59 | 31ced1d9a497db6540ffe6d6e11f6e1c01f12eb3abcdf4e083e86f2aad9d87a3 |
| results/lf_votes.csv | 7e99418c99c3046be1467ef300a35d07be3ff3c3300c70e86deabff8833b69af | c85fded2d991747edfe6c34f7f6f9990a531ddabce8a880dcaa33f39eb1c73b0 |
| simple_vote/weak_labels.csv | b34d2513fc0580567f8eff38bdf6a5cf984d0451042635c5cfff06b55acf17cf | e276fb1c477b086f38f90394427f1c1738a6d2d02d0f558018def2767ff26d6f |

</details>
