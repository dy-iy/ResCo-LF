# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 1372 | 206 |
| LF 覆盖 | 2044 → 1364 | 273 → 201 |
| LF 新增 / 丢失覆盖 | 281 / 961 | 58 / 130 |
| 聚合输出 | 2044 → 1361 | 273 → 201 |
| 新增 / 丢失输出 | 281 / 964 | 58 / 130 |
| 预测变化样本 | 1273 | 191 |
| 类别翻转 | 28 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 3 | 0 → 0 |
| 概率变化样本 | 1273 | 191 |
| 最大概率差的均值 | 0.057475 | 0.068118 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 18.47% | 10.11% |
| 全量 Macro-F1 | 27.10% | 20.08% |

验证集：修复 7 · 退化 126 · 新增误标 54


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_team_responsibilities | 1072 | 142 |
| lf_clerk_vague_posting | 282 | 54 |
| lf_scam_pitch_balance | 46 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | fee6f89edff522febfaab6ed1389f40f539a5c1473261b2d57444759a5264fec | 504152b77642fc07b937d4be72333f49286ae7c43ca3ae35065b49858b9ccf8c |
| results/lf_votes.csv | 5d50fd87babf3f3c6b5046c062cefc92ab92a3baa25d954d093df7766b2f45a9 | d7874f5ddb2336685b978c20d255bd2e27bcd0e2c9212761ec13f0a69b7239a0 |
| simple_vote/weak_labels.csv | 7dea390c15ab24e37ea865e16b4d652996757734c5ab92d67a2c983c4570bcb3 | 540188799154140593132c44de9fdce9ec456431e1830ccd41fd6ebff19f2b63 |

</details>
