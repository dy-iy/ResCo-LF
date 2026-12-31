# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1577 | 185 |
| LF 覆盖 | 2710 → 3131 | 347 → 399 |
| LF 新增 / 丢失覆盖 | 427 / 6 | 52 / 0 |
| 聚合输出 | 2686 → 3070 | 345 → 389 |
| 新增 / 丢失输出 | 432 / 48 | 51 / 7 |
| 预测变化样本 | 484 | 59 |
| 类别翻转 | 4 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 35 → 91 | 4 → 12 |
| 概率变化样本 | 501 | 61 |
| 最大概率差的均值 | 0.028601 | 0.028169 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.63% | 29.48% |
| 全量 Macro-F1 | 37.71% | 42.51% |

验证集：修复 42 · 退化 1 · 新增误标 10


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 247 | 22 |
| lf_negative_craft_flaws | 224 | 34 |
| lf_negative_concessive_verdict | 923 | 103 |
| lf_positive_emotional_resonance | 196 | 20 |
| lf_positive_endorsement_phrases | 199 | 33 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0d967d51fb3dccb723f16457c1ca34d68eac572b698fc6410bf195d6d85c443c | 19dd3624428b08b5927d3cb99d5750894b04c4724a6b9f48d7de4e51c90ff124 |
| results/lf_votes.csv | a7a0df3c4571345b11db5b68823ba42987f38172e715ca64464b62c67319a2aa | 5f731b9b5a5d5f0b063635e18b08441f99a542603768676a6f96d897b1355a17 |
| simple_vote/weak_labels.csv | e60bb445afc772cad621ddce3e8c645790a6710a4e7c55c6fb6944f911070ada | 0e7caed84aa023e903c10701aa622de373b45545daf6b30fb04b65c40cdc4012 |

</details>
