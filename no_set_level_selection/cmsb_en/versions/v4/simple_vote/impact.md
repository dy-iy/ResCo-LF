# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 60 | 14 |
| LF 覆盖 | 726 → 733 | 93 → 98 |
| LF 新增 / 丢失覆盖 | 27 / 20 | 9 / 4 |
| 聚合输出 | 710 → 719 | 92 → 98 |
| 新增 / 丢失输出 | 30 / 21 | 10 / 4 |
| 预测变化样本 | 51 | 14 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 19 → 20 | 1 → 1 |
| 概率变化样本 | 53 | 14 |
| 最大概率差的均值 | 0.014171 | 0.025641 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.31% | 35.38% |
| 全量 Macro-F1 | 47.18% | 51.10% |

验证集：修复 9 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_mkr_topic | 22 | 4 |
| lf_sexist_male_prescription | 5 | 4 |
| lf_sexist_domestic_role | 2 | 2 |
| lf_nonsexist_gender_comparison | 31 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 063a0595d6d638669adcbcabf535b2d4bc1e68a426573736d6b390103bb92db9 | 4dbb1fbb739192881d12a4283d1fb46be3175afd053fc8ac80e05d5762dc3ec8 |
| results/lf_votes.csv | 4ea84bedf52026ae2dfc14947bbaf619ec738f47d1cb94a659f76b00c1f9fbee | c2d5174de833c59de9c1cbaff4029d8ea6e04fbd5c023fb2dac78a3947584e5e |
| simple_vote/weak_labels.csv | 7803cf110cfd617e5c44277ad7b0f8b32048ebc072ca11efc30d4a8555375cbf | f72ba31488303b50f8216b93b08da902b9ed14f3ccf87b4618e9b002cead1ee5 |

</details>
