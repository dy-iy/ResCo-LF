# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 139 | 21 |
| LF 覆盖 | 474 → 560 | 64 → 77 |
| LF 新增 / 丢失覆盖 | 88 / 2 | 16 / 3 |
| 聚合输出 | 474 → 560 | 64 → 77 |
| 新增 / 丢失输出 | 88 / 2 | 16 / 3 |
| 预测变化样本 | 93 | 19 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 9 → 14 | 0 → 1 |
| 概率变化样本 | 503 | 73 |
| 最大概率差的均值 | 0.022190 | 0.034780 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 20.00% | 25.77% |
| 全量 Macro-F1 | 31.71% | 39.65% |

验证集：修复 15 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_women_appreciation | 3 | 3 |
| lf_sexist_generalizing_claim | 77 | 10 |
| lf_nonsexist_simile_banter | 45 | 5 |
| lf_sexist_girl_policing | 2 | 2 |
| lf_sexist_gender_prescription | 19 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 39fc1ad2223afa1c0c80f5f78c6774ecad5f901d5bbad96440bd71ee93da5408 | 702d6d83172dc8f00b3e6e238ae1f0aa48f79647d775e8ec402d29d3f8bc77c6 |
| results/lf_votes.csv | b04834826659a808f16b66d44f7ad039def4f2859bd32fd3409ebba6dba84863 | bddca47595eb2acbea171450d3e10da72326fead7f014a8b46aae0936f088398 |
| Snorkel/weak_labels.csv | 38ec666c6926d20a6dcd2869e1fd6d55d604c5ae5e4ded5adbd8d554e54d0c16 | baa3c650ed80f6ba88b25e13d14586d9253315c09116d310878208151339e538 |

</details>
