# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 3094 | 455 |
| LF 覆盖 | 6204 → 7041 | 906 → 1037 |
| LF 新增 / 丢失覆盖 | 842 / 5 | 133 / 2 |
| 聚合输出 | 6204 → 7041 | 906 → 1037 |
| 新增 / 丢失输出 | 842 / 5 | 133 / 2 |
| 预测变化样本 | 1008 | 152 |
| 类别翻转 | 161 | 17 |
| 投票未变但聚合预测变化 | 32 | 4 |
| LF 冲突 | 244 → 455 | 36 → 66 |
| 概率变化样本 | 6256 | 924 |
| 最大概率差的均值 | 0.073146 | 0.076700 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.21% | 48.79% |
| 全量 Macro-F1 | 58.29% | 63.42% |

验证集：修复 115 · 退化 11 · 新增误标 33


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
| Snorkel/metrics.json | ea028f8969dbedc64a1a1ef2949255b1eeefe708309018de7786bf8581c86f7d | 8b232b9266288839bfa98c172b5e209c4e702bde8092b621c1267f69fd7c077b |
| results/lf_votes.csv | 504b45c097c910e4344e6f8fd9c169870d29287feae92f03381bd27390d03f20 | 7bfd79ca0b799512cf30d7cde753dbdafe360630e3044b53cdbeb8d716a775de |
| Snorkel/weak_labels.csv | baa25909060781b890fd7db3d1daca67ed6ce01bf2599f07bd5e4a970ca52d55 | 05d12d8a33b90add845fae1bbdc4c70a27ae45be258a11f5c6f20625610ed3c3 |

</details>
