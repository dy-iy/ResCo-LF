# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 101 | 18 |
| LF 覆盖 | 630 → 700 | 88 → 103 |
| LF 新增 / 丢失覆盖 | 70 / 0 | 15 / 0 |
| 聚合输出 | 624 → 693 | 88 → 103 |
| 新增 / 丢失输出 | 71 / 2 | 15 / 0 |
| 预测变化样本 | 73 | 15 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 9 | 0 → 0 |
| 概率变化样本 | 73 | 15 |
| 最大概率差的均值 | 0.019839 | 0.028846 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 31.54% | 36.54% |
| 全量 Macro-F1 | 45.97% | 51.69% |

验证集：修复 13 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_sexist_group_trait_negative | 10 | 5 |
| lf_new_sexist_role_preference_exclusion | 5 | 4 |
| lf_new_sexist_hate_when_women | 9 | 1 |
| lf_new_nonsexist_like_a_man | 66 | 6 |
| lf_new_nonsexist_gender_epistemic_rhetorical | 11 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 37c7d6dd7da04d6dd3c8a2198f527120b44f671124f4842cb0c30d60b416d55d | 52733277d123d7c032030fa5e434fe26bce6d24d3ef204b78a3ffd55219ee7a2 |
| results/lf_votes.csv | 341ac4545b5138787a10a4de906554e8ced8c798cacdabfbe25df3647c8b5135 | cda5065b6a200612abe6c76fcf372c6457301aa9f13f75172d6cf522fe58f98c |
| simple_vote/weak_labels.csv | 0609f78aa0c6079dd9d0db36b9777f49863597194a179048c47eb26add9b4a77 | ddc4a8dd1864ef6bb1cef633de46a5dcb072d0fef8ff9a4d8cb2027aa10aaa02 |

</details>
