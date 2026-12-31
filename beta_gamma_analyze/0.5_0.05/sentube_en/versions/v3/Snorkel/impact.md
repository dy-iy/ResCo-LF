# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 5476 | 775 |
| LF 覆盖 | 3079 → 7496 | 417 → 1035 |
| LF 新增 / 丢失覆盖 | 4417 / 0 | 618 / 0 |
| 聚合输出 | 3079 → 7496 | 417 → 1035 |
| 新增 / 丢失输出 | 4417 / 0 | 618 / 0 |
| 预测变化样本 | 4472 | 626 |
| 类别翻转 | 55 | 8 |
| 投票未变但聚合预测变化 | 5 | 0 |
| LF 冲突 | 37 → 46 | 3 → 3 |
| 概率变化样本 | 7270 | 1009 |
| 最大概率差的均值 | 0.013135 | 0.013302 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.09% | 63.86% |
| 全量 Macro-F1 | 35.78% | 70.83% |

验证集：修复 621 · 退化 0 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_comment_reaction_nonspam | 4662 | 644 |
| lf_obfuscated_domain_link | 166 | 16 |
| lf_informal_banter_nonspam | 885 | 135 |
| lf_third_party_referral_funnel | 9 | 2 |
| lf_rhetorical_question_nonspam | 151 | 24 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b8e6e4c549a96aa7f8f405d8f4092619d0c65f327cc3f4d922b123adc89624a6 | b9a1fcba09a4cebcfb31278ccf6c32558e063aae46bdf3463abcfcbec7f582e6 |
| results/lf_votes.csv | 9641486796d476ee761b961035c61f6b2800da499f48fbd4e9223b5fbd9958ed | a360400bfe5f19939faabefc6f21303260ce5d3697bd161b7fc908b08bd540ab |
| Snorkel/weak_labels.csv | cea591543a1bfc1cc6cb9b66337bac9b491c103e9603172b748e6fb433d81396 | b5acf9ad0884fc7b82d822be9ec14dd8b4b43693bab987545c3be73509f52235 |

</details>
