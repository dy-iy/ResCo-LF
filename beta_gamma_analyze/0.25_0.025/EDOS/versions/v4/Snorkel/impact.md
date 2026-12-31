# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 592 | 93 |
| LF 覆盖 | 3095 → 3363 | 453 → 504 |
| LF 新增 / 丢失覆盖 | 284 / 16 | 51 / 0 |
| 聚合输出 | 3095 → 3363 | 453 → 504 |
| 新增 / 丢失输出 | 284 / 16 | 51 / 0 |
| 预测变化样本 | 327 | 52 |
| 类别翻转 | 27 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 23 → 31 | 1 → 2 |
| 概率变化样本 | 3371 | 502 |
| 最大概率差的均值 | 0.009246 | 0.010089 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.50% | 21.75% |
| 全量 Macro-F1 | 24.40% | 27.16% |

验证集：修复 45 · 退化 0 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_supportive_lexicon | 120 | 15 |
| lf_not_sexist_family_neutral_lexicon | 259 | 38 |
| lf_sexist_manosphere_lexicon | 170 | 23 |
| lf_not_sexist_denial_or_challenge | 23 | 10 |
| lf_sexist_universal_generalization | 32 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | ba66bfa431907e0a98877a47b10fed783dd95a89ad8306c885a1847595795bb9 | 9455b3e4cac7a56986b31ce2f14f1afe4cc72c4f7f0254c9275e869bd463381b |
| results/lf_votes.csv | 6ac9f650f5c5ac8e55396da4285086e3ab5051c44952493164a7f0868fdf5b66 | ad24b944d0025a7c8e0de0fbcf8399280e8b1edbd1e854d960c3ea05a7c0e415 |
| Snorkel/weak_labels.csv | e6993fda573e2632f64f778d69bca3f15455b4aae12816fa22fae06c566d813b | 88e7bd1f4ce605d2c1023c08f08ed5c8aadf6fea0048459d8c20e10349952a21 |

</details>
