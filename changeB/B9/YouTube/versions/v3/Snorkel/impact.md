# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 497 | 46 |
| LF 覆盖 | 864 → 895 | 73 → 83 |
| LF 新增 / 丢失覆盖 | 61 / 30 | 11 / 1 |
| 聚合输出 | 864 → 895 | 73 → 83 |
| 新增 / 丢失输出 | 61 / 30 | 11 / 1 |
| 预测变化样本 | 105 | 14 |
| 类别翻转 | 14 | 2 |
| 投票未变但聚合预测变化 | 8 | 2 |
| LF 冲突 | 1 → 4 | 1 → 4 |
| 概率变化样本 | 839 | 80 |
| 最大概率差的均值 | 0.069767 | 0.101526 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.50% | 68.33% |
| 全量 Macro-F1 | 71.28% | 80.69% |

验证集：修复 13 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 145 | 18 |
| lf_checkout_imperative_spam | 265 | 18 |
| lf_nostalgia_time_ham | 17 | 6 |
| lf_fan_address_ham | 115 | 18 |
| lf_plea_begging_spam | 97 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 65c83f3fd5b3e45084fab370870f1fe512712a0c5234510d333a5b1be08e9776 | 389a49d952f5d020cd1ddaf2285c14b2413090567c1534b98f7fa18a72bea63e |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | 3e1b672377f54ee71486314133f9b71c533671c276917b995dba1fd1514de965 |
| Snorkel/weak_labels.csv | d94484d483382640cf22ec8ac0f6a7bd5916224e9fb2bc5d0f4ee3dc5efafdbe | bb1107351e8a6e97658a76186bcdc39f64943af639b57246a3e4305bf2b9aeb8 |

</details>
