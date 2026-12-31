# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 43630 | 5506 |
| LF 覆盖 | 54479 → 66602 | 6668 → 8196 |
| LF 新增 / 丢失覆盖 | 12123 / 0 | 1528 / 0 |
| 聚合输出 | 52789 → 63975 | 6488 → 7841 |
| 新增 / 丢失输出 | 12587 / 1401 | 1562 / 209 |
| 预测变化样本 | 13989 | 1771 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3383 → 6227 | 330 → 745 |
| 概率变化样本 | 16719 | 2104 |
| 最大概率差的均值 | 0.105827 | 0.108740 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.29% | 57.98% |
| 全量 Macro-F1 | 63.91% | 69.80% |

验证集：修复 1202 · 退化 160 · 新增误标 360


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_team_season_lex | 12501 | 1854 |
| lf_tech_space_web_lex | 11040 | 1205 |
| lf_world_geopol_lex | 4450 | 616 |
| lf_world_agency_gov | 4474 | 598 |
| lf_biz_corp_fin_lex | 13872 | 1623 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ac36139808b5781fe69458660ffa21e536e25f2e4e6dacd9ce783e92a1683d31 | 278f1315db55fa797f29d96b5b0bcbb919b6300bd904ca16e7e00125522afc97 |
| results/lf_votes.csv | a16be0f29f18fbde83dfaea1dff7c98f85c466f29f3da2c11083bb95f78e3143 | 2c1ea30ba9aedfedf768e331dcc01201eab850008b1599980cb7718dbb7f3953 |
| simple_vote/weak_labels.csv | 9f151278bef1a7eac5d86856fe280f0499427a2efba66ecf428ad8f7c898ef67 | 45bba1de3207f7013836e42a89f29c83094d60f7d97507a512cb08574d18594f |

</details>
