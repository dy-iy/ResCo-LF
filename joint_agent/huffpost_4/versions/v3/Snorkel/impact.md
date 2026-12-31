# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2465 | 371 |
| LF 覆盖 | 5136 → 6256 | 735 → 903 |
| LF 新增 / 丢失覆盖 | 1120 / 0 | 168 / 0 |
| 聚合输出 | 5136 → 6256 | 735 → 903 |
| 新增 / 丢失输出 | 1120 / 0 | 168 / 0 |
| 预测变化样本 | 1170 | 178 |
| 类别翻转 | 50 | 10 |
| 投票未变但聚合预测变化 | 10 | 2 |
| LF 冲突 | 167 → 270 | 21 → 34 |
| 概率变化样本 | 6101 | 882 |
| 最大概率差的均值 | 0.102036 | 0.106435 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.18% | 44.12% |
| 全量 Macro-F1 | 50.81% | 58.41% |

验证集：修复 152 · 退化 4 · 新增误标 24


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_teams_athletes | 1191 | 165 |
| lf_world_crisis_authority_general | 305 | 53 |
| lf_tech_digital_social | 251 | 31 |
| lf_business_workplace_growth | 574 | 99 |
| lf_world_geopolitics_rights | 227 | 34 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d0f62740bd889ab06e0bd4cc833041f6d5b5de78dc9da804d9473f274de5e3d1 | 0e8210189e9fbf97e3ece48e0f14c1ed8b58a760bf8a54f56f51ec05bf232d1c |
| results/lf_votes.csv | e70bf18fc5276915edce8b5fa9cb4fb437073ab15898e467b60f061e862b860b | aff041112cc29d360f60d8c492f9a0dcf975ea06b771b87d88b1c5fbf3067864 |
| Snorkel/weak_labels.csv | a58dc23abdf32aa4dca8081b95bdf8c1e1af5ff2deee06ed8a42c0f7a9e0df14 | 84b6c2428b4bf584e46113bb33a52dad02e5099d6e4d7a2a50f0113e9e7f7066 |

</details>
