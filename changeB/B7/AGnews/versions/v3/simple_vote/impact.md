# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 19688 | 2308 |
| LF 覆盖 | 35852 → 44195 | 4170 → 5326 |
| LF 新增 / 丢失覆盖 | 9517 / 1174 | 1284 / 128 |
| 聚合输出 | 34655 → 42915 | 4038 → 5181 |
| 新增 / 丢失输出 | 10058 / 1798 | 1342 / 199 |
| 预测变化样本 | 11979 | 1552 |
| 类别翻转 | 123 | 11 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1536 → 1860 | 159 → 203 |
| 概率变化样本 | 12332 | 1581 |
| 最大概率差的均值 | 0.090703 | 0.094199 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.02% | 39.54% |
| 全量 Macro-F1 | 44.65% | 55.17% |

验证集：修复 1246 · 退化 103 · 新增误标 107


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
| simple_vote/metrics.json | ffa117eaff0ef9f7216309abddb40dc1e6ec25bc45cac8e13a6ae470a580fe49 | 4b69bcf2a3c89047cadbbd088a853daac663c7e2d2beca93545ba76f5f5c1f57 |
| results/lf_votes.csv | c969ce23f62beda297474c41bf0a75d803441b6ff65e3ac64b9e3f23aa5a0bba | e6cbf2c221748d6b6bb1ec2fc0d14fb16fb66f682128621a95c04372bb55a381 |
| simple_vote/weak_labels.csv | d7c0601f8831570f9bdb64b7ea6a10013d8ae9306ddffdb224a121554ab0f336 | a85665fb81bc5a9b9dff1336f7a2a79bd0a9bcc26f7eb3510c32d439c22bd6b7 |

</details>
