# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2946 | 379 |
| LF 覆盖 | 1759 → 3913 | 262 → 555 |
| LF 新增 / 丢失覆盖 | 2154 / 0 | 293 / 0 |
| 聚合输出 | 1759 → 3913 | 262 → 555 |
| 新增 / 丢失输出 | 2154 / 0 | 293 / 0 |
| 预测变化样本 | 2211 | 296 |
| 类别翻转 | 57 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 39 → 59 | 3 → 4 |
| 概率变化样本 | 3107 | 461 |
| 最大概率差的均值 | 0.008328 | 0.005947 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 15.29% | 33.58% |
| 全量 Macro-F1 | 21.80% | 40.90% |

验证集：修复 293 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_vehicle_opinion_thread | 652 | 150 |
| lf_search_money_scheme | 74 | 5 |
| lf_free_device_testimonial | 123 | 8 |
| lf_first_person_product_balance | 1998 | 220 |
| lf_laughter_conversational | 854 | 129 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | c1cca6bda62bbb6237e821ac8a57f324ce87e293dd51ab2f75edf7232a6a0cea | 236d40ad7cd34fbb5e47778c1243dab704ec502124dd7242b8873dd416bf8cae |
| results/lf_votes.csv | 678099bbfc2ea0854520ebb084648c848dcad01ba0a4e7ff212044d3c3f8ae8b | ec7aba550d1e3c146e1d5dae204ba306afa65b593b3f201e663eed25d0b72293 |
| Snorkel/weak_labels.csv | d0fcada4551e8f1f2c47e14de9023c2a860ebe85569cf426402cfd34800e818b | e847258523a251b0554b38b649ddf4656f4a7ea88bbf99b0e4665ead222bea41 |

</details>
