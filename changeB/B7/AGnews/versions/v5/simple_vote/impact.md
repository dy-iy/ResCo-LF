# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 29087 | 3406 |
| LF 覆盖 | 51884 → 59882 | 6314 → 7380 |
| LF 新增 / 丢失覆盖 | 7998 / 0 | 1066 / 0 |
| 聚合输出 | 50203 → 58082 | 6125 → 7169 |
| 新增 / 丢失输出 | 8785 / 906 | 1144 / 100 |
| 预测变化样本 | 9774 | 1248 |
| 类别翻转 | 83 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2737 → 4597 | 289 → 464 |
| 概率变化样本 | 11425 | 1393 |
| 最大概率差的均值 | 0.071569 | 0.073964 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 46.77% | 54.85% |
| 全量 Macro-F1 | 61.78% | 68.61% |

验证集：修复 1017 · 退化 47 · 新增误标 131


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
| simple_vote/metrics.json | 55938eeea694873362fdba9fe2aba83102bb29f96fbc8a7ca080d33e06d141af | 72ff18d807876f2d1485d463d0debc9dde4d8de498d5b49101cf45e715cd3c6b |
| results/lf_votes.csv | 1f51e7b04446304bca0dbdcfb95b603be5aaa3e74b0e836a3bff98bc5774fe64 | 839fb3c3bd3f79fa95585d9b9e1cab4df0cf2f4f15c67bc2820dc9490fa0a764 |
| simple_vote/weak_labels.csv | 790dcf0de515e9f28ac9fc071004adc1e8c5fa853a552a30408187b6f2fc7a4f | fe798bc41a93bd4a8f23bd97dea328eb58d60827178e89225255ce22a868d8c3 |

</details>
