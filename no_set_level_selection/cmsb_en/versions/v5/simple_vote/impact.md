# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 123 | 24 |
| LF 覆盖 | 733 → 786 | 98 → 110 |
| LF 新增 / 丢失覆盖 | 57 / 4 | 14 / 2 |
| 聚合输出 | 719 → 769 | 98 → 110 |
| 新增 / 丢失输出 | 58 / 8 | 14 / 2 |
| 预测变化样本 | 66 | 16 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 20 → 24 | 1 → 1 |
| 概率变化样本 | 66 | 17 |
| 最大概率差的均值 | 0.017919 | 0.031090 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 35.38% | 40.77% |
| 全量 Macro-F1 | 51.10% | 57.35% |

验证集：修复 14 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_disclaimer | 6 | 2 |
| lf_sexist_analogy_role | 10 | 6 |
| lf_sexist_hashtag_disclaimer | 46 | 5 |
| lf_sexist_preference_rejection | 22 | 4 |
| lf_nonsexist_quote_aphorism | 40 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4dbb1fbb739192881d12a4283d1fb46be3175afd053fc8ac80e05d5762dc3ec8 | 3c77d79a5fa86ef980b4630fd42a41b0c8caa64ffb684ecdd7ad268a9986e260 |
| results/lf_votes.csv | c2d5174de833c59de9c1cbaff4029d8ea6e04fbd5c023fb2dac78a3947584e5e | aed05427363b45840e6ae8996a2eeb9a1206430991413e21a1f8545b9a9a6542 |
| simple_vote/weak_labels.csv | f72ba31488303b50f8216b93b08da902b9ed14f3ccf87b4618e9b002cead1ee5 | 9eef53e175ae30f901ecda995ec1e049f7978747614658d7a6b7724fb78b4f26 |

</details>
