# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 19518 | 2301 |
| LF 覆盖 | 44195 → 51884 | 5326 → 6314 |
| LF 新增 / 丢失覆盖 | 8156 / 467 | 1036 / 48 |
| 聚合输出 | 42915 → 50203 | 5181 → 6125 |
| 新增 / 丢失输出 | 8383 / 1095 | 1054 / 110 |
| 预测变化样本 | 9491 | 1170 |
| 类别翻转 | 13 | 6 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1860 → 2737 | 203 → 289 |
| 概率变化样本 | 9913 | 1211 |
| 最大概率差的均值 | 0.071768 | 0.071568 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 39.54% | 46.77% |
| 全量 Macro-F1 | 55.17% | 61.78% |

验证集：修复 936 · 退化 69 · 新增误标 124


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_technology_science | 1285 | 151 |
| lf_world_un_disaster_conflict_lexicon | 9642 | 982 |
| lf_scitech_online_media_digital_lexicon | 5931 | 723 |
| lf_business_retail_consumer_lexicon | 1110 | 266 |
| lf_business_macro_indicators_lexicon | 1546 | 203 |
| lf_business_housing_mortgage_lexicon | 707 | 60 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4b69bcf2a3c89047cadbbd088a853daac663c7e2d2beca93545ba76f5f5c1f57 | 55938eeea694873362fdba9fe2aba83102bb29f96fbc8a7ca080d33e06d141af |
| results/lf_votes.csv | e6cbf2c221748d6b6bb1ec2fc0d14fb16fb66f682128621a95c04372bb55a381 | 1f51e7b04446304bca0dbdcfb95b603be5aaa3e74b0e836a3bff98bc5774fe64 |
| simple_vote/weak_labels.csv | a85665fb81bc5a9b9dff1336f7a2a79bd0a9bcc26f7eb3510c32d439c22bd6b7 | 790dcf0de515e9f28ac9fc071004adc1e8c5fa853a552a30408187b6f2fc7a4f |

</details>
