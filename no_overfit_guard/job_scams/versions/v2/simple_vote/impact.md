# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 7687 | 936 |
| LF 覆盖 | 2044 → 7747 | 273 → 956 |
| LF 新增 / 丢失覆盖 | 5840 / 137 | 703 / 20 |
| 聚合输出 | 2044 → 7681 | 273 → 947 |
| 新增 / 丢失输出 | 5792 / 155 | 695 / 21 |
| 预测变化样本 | 5955 | 719 |
| 类别翻转 | 8 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 75 | 0 → 9 |
| 概率变化样本 | 5964 | 719 |
| 最大概率差的均值 | 0.263688 | 0.253511 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 18.47% | 64.40% |
| 全量 Macro-F1 | 27.10% | 62.26% |

验证集：修复 674 · 退化 20 · 新增误标 24


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_team_responsibilities | 1072 | 142 |
| lf_new_role_development_nonscam | 7477 | 899 |
| lf_new_corp_boilerplate_scam | 103 | 16 |
| lf_new_clerical_vague_scam | 25 | 9 |
| lf_new_slash_title_scam | 9 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | fee6f89edff522febfaab6ed1389f40f539a5c1473261b2d57444759a5264fec | ef28de816d1af4b022c642c73dafdda4fa97d47395ce95440260cf2ac298482c |
| results/lf_votes.csv | 5d50fd87babf3f3c6b5046c062cefc92ab92a3baa25d954d093df7766b2f45a9 | 699df4419e3619362c862489412ca44ab5469cbc8b630435813e1410a393efe3 |
| simple_vote/weak_labels.csv | 7dea390c15ab24e37ea865e16b4d652996757734c5ab92d67a2c983c4570bcb3 | e3e2877c3bf5d49ccee01b162bd4c158a655abc3af5a7fe3c4e6a603f933624c |

</details>
