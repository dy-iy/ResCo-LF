# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 425 | 71 |
| LF 覆盖 | 1592 → 1872 | 239 → 276 |
| LF 新增 / 丢失覆盖 | 318 / 38 | 50 / 13 |
| 聚合输出 | 1586 → 1861 | 238 → 275 |
| 新增 / 丢失输出 | 319 / 44 | 50 / 13 |
| 预测变化样本 | 365 | 64 |
| 类别翻转 | 2 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 11 | 1 → 1 |
| 概率变化样本 | 365 | 64 |
| 最大概率差的均值 | 0.013107 | 0.016250 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 11.25% | 12.60% |
| 全量 Macro-F1 | 19.25% | 22.54% |

验证集：修复 36 · 退化 9 · 新增误标 15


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
| simple_vote/metrics.json | a1c36f6c14f591b43bb9756f97c81adeaaa8994573553411dcd0f68df73eb51d | 7e24cf2073f6afa7bbfa6ff8429025142a5721a78c6bd8ab58dc0fd267bb54b8 |
| results/lf_votes.csv | 73178999648ebb2af53f184f8a6543482f4387813c578a1262d270fdaf8f0e9c | 226b6ec104876624033ee1fd32c53896bfc24fd8795b0d81b5c3d5d2c90adfa2 |
| simple_vote/weak_labels.csv | 6a8278785807ee7572b6c2db36153061036c5edebbb60bdf59771fc11fee4211 | 3ef43347dbce18c325acbd4f6cdc8c06ff73494d9e22a42fff705a41bc624f45 |

</details>
