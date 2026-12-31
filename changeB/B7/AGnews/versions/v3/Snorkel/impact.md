# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 19688 | 2308 |
| LF 覆盖 | 35852 → 44195 | 4170 → 5326 |
| LF 新增 / 丢失覆盖 | 9517 / 1174 | 1284 / 128 |
| 聚合输出 | 35852 → 44195 | 4170 → 5326 |
| 新增 / 丢失输出 | 9517 / 1174 | 1284 / 128 |
| 预测变化样本 | 11924 | 1535 |
| 类别翻转 | 1233 | 123 |
| 投票未变但聚合预测变化 | 104 | 11 |
| LF 冲突 | 1536 → 1860 | 159 → 203 |
| 概率变化样本 | 45369 | 5454 |
| 最大概率差的均值 | 0.103581 | 0.103203 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.62% | 40.30% |
| 全量 Macro-F1 | 45.23% | 55.81% |

验证集：修复 1269 · 退化 107 · 新增误标 132


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_corporate_action | 3215 | 325 |
| lf_sports_score_result_pattern | 2719 | 462 |
| lf_scitech_consumer_digital_lexicon | 5795 | 624 |
| lf_business_deal_finance_lexicon | 7915 | 761 |
| lf_sports_personnel_lexicon | 1706 | 263 |
| lf_business_trade_policy_lexicon | 288 | 81 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 194e4f166df30471ed5a6619c933c31a846339b6313abf53dabf5c335fb22357 | 27789d1185fac61198b66ec5c6b6c6e9881fbc5c18c63ae2252d616dd9142991 |
| results/lf_votes.csv | c969ce23f62beda297474c41bf0a75d803441b6ff65e3ac64b9e3f23aa5a0bba | e6cbf2c221748d6b6bb1ec2fc0d14fb16fb66f682128621a95c04372bb55a381 |
| Snorkel/weak_labels.csv | 2307d16ecd03efb863b061efb5d7c26a9fc631dd70cb068f53b22193f18331d4 | 2f29effea4f8212089724986f406d1be4dfc65d50d4a19e371ce1cfe6fd4d7fe |

</details>
