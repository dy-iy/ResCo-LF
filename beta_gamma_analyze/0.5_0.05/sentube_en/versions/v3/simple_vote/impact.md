# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 5476 | 775 |
| LF 覆盖 | 3079 → 7496 | 417 → 1035 |
| LF 新增 / 丢失覆盖 | 4417 / 0 | 618 / 0 |
| 聚合输出 | 3077 → 7488 | 415 → 1034 |
| 新增 / 丢失输出 | 4417 / 6 | 619 / 0 |
| 预测变化样本 | 4424 | 619 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 46 | 3 → 3 |
| 概率变化样本 | 4454 | 620 |
| 最大概率差的均值 | 0.195633 | 0.193040 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.84% | 64.48% |
| 全量 Macro-F1 | 57.80% | 84.05% |

验证集：修复 619 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | 585e41ed414ce32be1a727555ff7014bc3f1a288c3494a9585fe936c13bc39d7 | f69d7c2a8ba231dcc09f1e2098f6ae931155df13e2e180b4af9f32bb076639b6 |
| results/lf_votes.csv | 9641486796d476ee761b961035c61f6b2800da499f48fbd4e9223b5fbd9958ed | a360400bfe5f19939faabefc6f21303260ce5d3697bd161b7fc908b08bd540ab |
| simple_vote/weak_labels.csv | d53f6daa4cd68a841bc297004f6131d81b587ce4041ed684fde8b43737cf7b41 | 963d243782050e78d799aa55a2be6e4bfe9d7d2bd5ccdbe462fccd0473a88ac6 |

</details>
