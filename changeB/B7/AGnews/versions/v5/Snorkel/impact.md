# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 29087 | 3406 |
| LF 覆盖 | 51884 → 59882 | 6314 → 7380 |
| LF 新增 / 丢失覆盖 | 7998 / 0 | 1066 / 0 |
| 聚合输出 | 51884 → 59882 | 6314 → 7380 |
| 新增 / 丢失输出 | 7998 / 0 | 1066 / 0 |
| 预测变化样本 | 10059 | 1274 |
| 类别翻转 | 2061 | 208 |
| 投票未变但聚合预测变化 | 282 | 40 |
| LF 冲突 | 2737 → 4597 | 289 → 464 |
| 概率变化样本 | 58810 | 7307 |
| 最大概率差的均值 | 0.129063 | 0.127726 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 47.52% | 55.68% |
| 全量 Macro-F1 | 62.15% | 68.92% |

验证集：修复 1071 · 退化 91 · 新增误标 197


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_competition_lexicon | 7972 | 1196 |
| lf_business_energy_company_lexicon | 13521 | 1271 |
| lf_scitech_science_media_lexicon | 8055 | 906 |
| lf_sports_match_report_pattern | 627 | 173 |
| lf_business_corporate_money_pattern | 3241 | 350 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bc0b7f6d658505aaaa57962fc35e9775d201ec4cff347b7df79ed985891f2adb | 98e2409817fa204de0f8a1a99067ff509251011190d448201b02b2ce3d610b8d |
| results/lf_votes.csv | 1f51e7b04446304bca0dbdcfb95b603be5aaa3e74b0e836a3bff98bc5774fe64 | 839fb3c3bd3f79fa95585d9b9e1cab4df0cf2f4f15c67bc2820dc9490fa0a764 |
| Snorkel/weak_labels.csv | c8c8a7d64f0b353560530ea1af2dac22e9cdd6c6f70945b55f1feede6c17c374 | 66ed87d1fd8b7cb1d51cd8ad6ca982ad145408270812636289f264ccf03b9adc |

</details>
