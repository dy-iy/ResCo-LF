# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 15210 | 2028 |
| LF 覆盖 | 40509 → 47099 | 4826 → 5801 |
| LF 新增 / 丢失覆盖 | 6720 / 130 | 1003 / 28 |
| 聚合输出 | 40509 → 47099 | 4826 → 5801 |
| 新增 / 丢失输出 | 6720 / 130 | 1003 / 28 |
| 预测变化样本 | 7517 | 1115 |
| 类别翻转 | 667 | 84 |
| 投票未变但聚合预测变化 | 232 | 20 |
| LF 冲突 | 1655 → 2391 | 162 → 216 |
| 概率变化样本 | 44956 | 5638 |
| 最大概率差的均值 | 0.094096 | 0.098138 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.36% | 43.66% |
| 全量 Macro-F1 | 51.85% | 58.79% |

验证集：修复 927 · 退化 51 · 新增误标 157


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_politics | 344 | 72 |
| lf_scitech_web_online_game | 6458 | 764 |
| lf_world_officials_casualties | 5745 | 636 |
| lf_biz_retail_consumer_lex | 1288 | 253 |
| lf_sports_incident_league | 306 | 134 |
| lf_sports_team_coach_lex | 1315 | 203 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 39122bcdb12b975c527782fad85f9fdc1f59e93a58bbdac0ee94f83c6b24f135 | 7a7cf9b2ae3ed38d825a2c431c20b040f9353b2ab728009f689dc64d1fc443c8 |
| results/lf_votes.csv | a492d6401b1b47752ba033a8c866ad2fc33e990fee1dc8164f98528e2e9fcab9 | f6ae753dd8e1859e63c506539706d5ed25d237aa57ede9659c550d2ffc41dbf5 |
| Snorkel/weak_labels.csv | ae93d9028160bc65835c34bde72a7723c55cf7e9c030351cafc641e50d7a8ef3 | 9a540b2e3494b992a12c84520d4e922db589572840671eabb7e1c4f8ab29dbd0 |

</details>
