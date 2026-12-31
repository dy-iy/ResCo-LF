# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 6848 | 845 |
| LF 覆盖 | 1364 → 7238 | 201 → 917 |
| LF 新增 / 丢失覆盖 | 5893 / 19 | 718 / 2 |
| 聚合输出 | 1364 → 7238 | 201 → 917 |
| 新增 / 丢失输出 | 5893 / 19 | 718 / 2 |
| 预测变化样本 | 5916 | 721 |
| 类别翻转 | 4 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 129 | 0 → 16 |
| 概率变化样本 | 7213 | 913 |
| 最大概率差的均值 | 0.025867 | 0.025914 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 13.41% | 61.73% |
| 全量 Macro-F1 | 23.20% | 49.93% |

验证集：修复 690 · 退化 2 · 新增误标 29


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_scam_pitch_balance | 40 | 9 |
| lf_scam_vacancy_apply_pattern | 15 | 3 |
| lf_prof_role_lexicon | 6715 | 829 |
| lf_professional_requirement_balance | 980 | 119 |
| lf_posting_sections_structural | 712 | 89 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b8aa91d4a0485f96582799b213b978632449942b84ab064a754bec3c3912126b | ad0ae017f0be2e07dff26c57b68f83170182fba3d707f81c039cffddc54da85d |
| results/lf_votes.csv | d7874f5ddb2336685b978c20d255bd2e27bcd0e2c9212761ec13f0a69b7239a0 | f74e95ab958b44f291ef526519c7a68a5fca146b6c6e0755d4dbde772ba215f3 |
| Snorkel/weak_labels.csv | e14f0040bd753ce8b71c45fa7d2c16e983ddfad2df696671d0c1e848eba14d05 | 0c4b3ae1004b3f224b2e100350d038b329ab48a2d40217baf54b51a5e528cc00 |

</details>
