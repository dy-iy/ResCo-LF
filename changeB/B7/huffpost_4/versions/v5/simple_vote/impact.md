# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 3094 | 455 |
| LF 覆盖 | 6204 → 7041 | 906 → 1037 |
| LF 新增 / 丢失覆盖 | 842 / 5 | 133 / 2 |
| 聚合输出 | 6050 → 6841 | 884 → 1005 |
| 新增 / 丢失输出 | 881 / 90 | 139 / 18 |
| 预测变化样本 | 978 | 158 |
| 类别翻转 | 7 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 244 → 455 | 36 → 66 |
| 概率变化样本 | 1154 | 182 |
| 最大概率差的均值 | 0.055260 | 0.061312 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 42.51% | 48.09% |
| 全量 Macro-F1 | 57.86% | 63.17% |

验证集：修复 115 · 退化 11 · 新增误标 25


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_workplace_lexicon | 46 | 7 |
| lf_world_intl_lexicon | 1021 | 155 |
| lf_scitech_space_tech_lexicon | 901 | 129 |
| lf_biz_softskill_lexicon | 1155 | 162 |
| lf_biz_advice_structure | 303 | 57 |
| lf_biz_global_econ_lexicon | 62 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6fb74903f5b37ade5d406b65b12942877851140337eca72ab199245e2357e5fd | 023f33e9cde8528c90a0cbdbf23ec8507bca60dcb6b3ecc56f100900d1f0207a |
| results/lf_votes.csv | 504b45c097c910e4344e6f8fd9c169870d29287feae92f03381bd27390d03f20 | 7bfd79ca0b799512cf30d7cde753dbdafe360630e3044b53cdbeb8d716a775de |
| simple_vote/weak_labels.csv | 17c57de17066de8bbefef05a979a8ace1fd11139d3bef384324daf87565ec4d8 | 2717698a835b3cd5d2bfbfb4b3e7215cf48dfe9a895697608dbbb5a3251c62b5 |

</details>
