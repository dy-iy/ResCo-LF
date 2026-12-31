# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1958 | 306 |
| LF 覆盖 | 5897 → 6204 | 853 → 906 |
| LF 新增 / 丢失覆盖 | 307 / 0 | 53 / 0 |
| 聚合输出 | 5897 → 6204 | 853 → 906 |
| 新增 / 丢失输出 | 307 / 0 | 53 / 0 |
| 预测变化样本 | 377 | 61 |
| 类别翻转 | 70 | 8 |
| 投票未变但聚合预测变化 | 28 | 2 |
| LF 冲突 | 224 → 244 | 32 → 36 |
| 概率变化样本 | 6100 | 894 |
| 最大概率差的均值 | 0.063223 | 0.068093 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.37% | 43.21% |
| 全量 Macro-F1 | 55.68% | 58.29% |

验证集：修复 55 · 退化 2 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_athlete_competition | 1114 | 166 |
| lf_business_career_advice | 177 | 30 |
| lf_world_foreign_politics | 227 | 43 |
| lf_business_money_economy | 284 | 48 |
| lf_scitech_science_terms | 199 | 27 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8ed07d89c850b424c73494ff83bbe052ba8d5dda101ab9082455677e6342d50a | ea028f8969dbedc64a1a1ef2949255b1eeefe708309018de7786bf8581c86f7d |
| results/lf_votes.csv | 8991c5363f58ad59f79bb9333a8f87e5ecf8ff8ee8e76836ce75b26008391944 | 504b45c097c910e4344e6f8fd9c169870d29287feae92f03381bd27390d03f20 |
| Snorkel/weak_labels.csv | 9fb7530758dfee39dd323a60cd5c1d3603e170e5a75c104ccd363916e6338242 | baa25909060781b890fd7db3d1daca67ed6ce01bf2599f07bd5e4a970ca52d55 |

</details>
