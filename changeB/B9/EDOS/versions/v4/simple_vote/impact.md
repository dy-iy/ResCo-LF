# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 3142 | 465 |
| LF 覆盖 | 1925 → 3734 | 296 → 560 |
| LF 新增 / 丢失覆盖 | 1888 / 79 | 279 / 15 |
| 聚合输出 | 1918 → 3705 | 295 → 554 |
| 新增 / 丢失输出 | 1888 / 101 | 277 / 18 |
| 预测变化样本 | 1989 | 295 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 34 | 1 → 6 |
| 概率变化样本 | 1993 | 295 |
| 最大概率差的均值 | 0.071083 | 0.073750 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 13.90% | 25.70% |
| 全量 Macro-F1 | 23.19% | 37.59% |

验证集：修复 248 · 退化 12 · 新增误标 29


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_advice_no_insult | 92 | 15 |
| lf_new_sexist_slur_insult | 324 | 52 |
| lf_new_not_sexist_social_media | 2482 | 356 |
| lf_new_sexist_gender_mock | 19 | 10 |
| lf_new_not_sexist_analytical | 265 | 38 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1e510541bdd8a282bc74fe3ecb94616afb2cce6b5d680898f0266dc7b3ded978 | 05f558bbb797c2d8ffc4a936fbc1a160a5d7e9b52eff64e4c9a8af0ff3d0943e |
| results/lf_votes.csv | b0652b5d5d0d39f6b370436b5ce2b96b607c7dc9aea42f4d50ed7da421523267 | 006451074ba9feef253e8f697cf9cc4b3c7bf550b9c6a4fedc8c4f769c2fe7e3 |
| simple_vote/weak_labels.csv | 9d3a621edd62ff4d099277edb67905d300a653fc1ae79659b557f4323d32e71b | 45b6016f898a742f230d1a0db120ab30678c319bda10da22c1f5f5fa56b34c1f |

</details>
