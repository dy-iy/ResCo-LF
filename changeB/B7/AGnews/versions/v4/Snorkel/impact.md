# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 19518 | 2301 |
| LF 覆盖 | 44195 → 51884 | 5326 → 6314 |
| LF 新增 / 丢失覆盖 | 8156 / 467 | 1036 / 48 |
| 聚合输出 | 44195 → 51884 | 5326 → 6314 |
| 新增 / 丢失输出 | 8156 / 467 | 1036 / 48 |
| 预测变化样本 | 9740 | 1205 |
| 类别翻转 | 1117 | 121 |
| 投票未变但聚合预测变化 | 528 | 48 |
| LF 冲突 | 1860 → 2737 | 203 → 289 |
| 概率变化样本 | 51317 | 6294 |
| 最大概率差的均值 | 0.110784 | 0.109834 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.30% | 47.52% |
| 全量 Macro-F1 | 55.81% | 62.15% |

验证集：修复 964 · 退化 98 · 新增误标 188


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
| Snorkel/metrics.json | 27789d1185fac61198b66ec5c6b6c6e9881fbc5c18c63ae2252d616dd9142991 | bc0b7f6d658505aaaa57962fc35e9775d201ec4cff347b7df79ed985891f2adb |
| results/lf_votes.csv | e6cbf2c221748d6b6bb1ec2fc0d14fb16fb66f682128621a95c04372bb55a381 | 1f51e7b04446304bca0dbdcfb95b603be5aaa3e74b0e836a3bff98bc5774fe64 |
| Snorkel/weak_labels.csv | 2f29effea4f8212089724986f406d1be4dfc65d50d4a19e371ce1cfe6fd4d7fe | c8c8a7d64f0b353560530ea1af2dac22e9cdd6c6f70945b55f1feede6c17c374 |

</details>
