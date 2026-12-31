# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 425 | 71 |
| LF 覆盖 | 1592 → 1872 | 239 → 276 |
| LF 新增 / 丢失覆盖 | 318 / 38 | 50 / 13 |
| 聚合输出 | 1592 → 1872 | 239 → 276 |
| 新增 / 丢失输出 | 318 / 38 | 50 / 13 |
| 预测变化样本 | 412 | 69 |
| 类别翻转 | 56 | 6 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 11 | 1 → 1 |
| 概率变化样本 | 1910 | 289 |
| 最大概率差的均值 | 0.005793 | 0.006756 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 9.20% | 10.60% |
| 全量 Macro-F1 | 11.26% | 13.66% |

验证集：修复 37 · 退化 9 · 新增误标 19


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 181 | 33 |
| lf_sexist_generalization_stereotype | 180 | 27 |
| lf_sexist_misogynist_threat | 72 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | dda57b59e53c55b4ee6bee2da5f238bc3eadcc5fd9b991d927b3cc933830aad3 | a1cc73405403946c00d921a7603bde89e5b6de45f65e8bb4bc7bcd463c2df74f |
| results/lf_votes.csv | 73178999648ebb2af53f184f8a6543482f4387813c578a1262d270fdaf8f0e9c | 226b6ec104876624033ee1fd32c53896bfc24fd8795b0d81b5c3d5d2c90adfa2 |
| Snorkel/weak_labels.csv | 2273ac96b48d99a44316f9449ff66f8082b96152170ce3dae0943ae5f63d5e2d | 8e8abadb2a9c16d13e7769fa01e999f725197f3ff24c12939bbbe74bc739701c |

</details>
