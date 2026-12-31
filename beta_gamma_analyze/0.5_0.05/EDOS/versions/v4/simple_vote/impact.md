# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 3259 | 494 |
| LF 覆盖 | 2254 → 4503 | 343 → 678 |
| LF 新增 / 丢失覆盖 | 2521 / 272 | 378 / 43 |
| 聚合输出 | 2149 → 4431 | 327 → 660 |
| 新增 / 丢失输出 | 2595 / 313 | 387 / 54 |
| 预测变化样本 | 2943 | 447 |
| 类别翻转 | 35 | 6 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 115 → 92 | 16 → 22 |
| 概率变化样本 | 2962 | 448 |
| 最大概率差的均值 | 0.106640 | 0.112917 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 13.55% | 29.00% |
| 全量 Macro-F1 | 24.48% | 37.23% |

验证集：修复 330 · 退化 21 · 新增误标 63


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_violent_threat_female | 415 | 62 |
| lf_new_class0_generic_profanity | 1976 | 300 |
| lf_new_class1_stereotype_generalization | 240 | 41 |
| lf_new_class1_gendered_mockery_roles | 38 | 4 |
| lf_new_class0_positive_women_lexicon | 754 | 117 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 726e548de53b52b450c64da4994b2078eb32d7ff2f7fe6cd7b1dffca0b97d006 | 0fc427f3ec4fc052ae4d7256c3ad29a0ff2cb427e3dbfbb80baa53fcca49f80a |
| results/lf_votes.csv | 107395b4c025461273d289213b2727bf904c3e80343046dd0ae39e861e0a2e26 | 9b9a2de7cb0ab9d6ed21a66e4c3a1cee6aabd1e5d146779814e83f5f585411d8 |
| simple_vote/weak_labels.csv | fe4595fe8cdfda1163caae9f3d8525e48e507ceec8c0fe3edc2d4c81a52d287c | e8f2c8388676c2fc23c6144e876f2c9c8fef526c964ffb366c8866e24deb5dad |

</details>
