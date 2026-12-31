# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 20096 | 2522 |
| LF 覆盖 | 47679 → 52702 | 5885 → 6600 |
| LF 新增 / 丢失覆盖 | 5796 / 773 | 793 / 78 |
| 聚合输出 | 47679 → 52702 | 5885 → 6600 |
| 新增 / 丢失输出 | 5796 / 773 | 793 / 78 |
| 预测变化样本 | 7703 | 987 |
| 类别翻转 | 1134 | 116 |
| 投票未变但聚合预测变化 | 141 | 15 |
| LF 冲突 | 2523 → 2576 | 284 → 312 |
| 概率变化样本 | 50932 | 6392 |
| 最大概率差的均值 | 0.112309 | 0.117333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.77% | 49.37% |
| 全量 Macro-F1 | 58.23% | 63.03% |

验证集：修复 768 · 退化 97 · 新增误标 135


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_corporate_action | 2988 | 320 |
| lf_tech_online_services | 5092 | 613 |
| lf_sports_team_coach | 5719 | 840 |
| lf_world_agency_official | 5131 | 601 |
| lf_business_deal_money | 1908 | 217 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 4d51d290ddac20b9d14f696335dce267aeca293e04d31a4f97b957e3987ae757 | 42247af8a667fe9cd7338749be60c2bec66b3f476bab63c10734474e03d8b81d |
| results/lf_votes.csv | fd501f6702c1c70880542cdde2631372209f25cfcf6590a302c4ac2ee0d49cd9 | 05768705873f01ecf3f094c14440e1db262383951dc0a1082347a788d73c2a00 |
| Snorkel/weak_labels.csv | 583293beb2350c302975a127a11d399e70cdb4e1dce03dcb440cbe8227730348 | cf05c9cb9eb3a7ee9277e445946fea3ebffef4bddaab5da3ab36d6329ca3fc01 |

</details>
