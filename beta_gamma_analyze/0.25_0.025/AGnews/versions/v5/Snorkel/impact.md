# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 15652 | 1880 |
| LF 覆盖 | 49994 → 54961 | 6195 → 6841 |
| LF 新增 / 丢失覆盖 | 5055 / 88 | 662 / 16 |
| 聚合输出 | 49994 → 54961 | 6195 → 6841 |
| 新增 / 丢失输出 | 5055 / 88 | 662 / 16 |
| 预测变化样本 | 5566 | 735 |
| 类别翻转 | 423 | 57 |
| 投票未变但聚合预测变化 | 67 | 6 |
| LF 冲突 | 2757 → 2914 | 307 → 345 |
| 概率变化样本 | 49831 | 6325 |
| 最大概率差的均值 | 0.080888 | 0.081856 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 46.74% | 50.89% |
| 全量 Macro-F1 | 61.63% | 64.87% |

验证集：修复 540 · 退化 42 · 新增误标 173


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_technology_computing | 836 | 87 |
| lf_world_diplomacy_conflict | 6637 | 804 |
| lf_scitech_nature_signals | 4531 | 562 |
| lf_scitech_media_telecom | 2473 | 320 |
| lf_business_legal_distress | 1565 | 156 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 3c80defd9e2a12eed35d5d7f6f5ffa471e1a14f5d088870ecd0e188879f19719 | e194953ae0f1bb2ff71068d5db636238749b903875945bb20b89e0ce48e71d10 |
| results/lf_votes.csv | 7199b234684e875956366461dae3c7ec56bc58b7532edf9bfd99b370610bd82d | 1442b73a51133c840e863269c5aef679f2d8a6f036861de86f949e745f4e9c2e |
| Snorkel/weak_labels.csv | a824a6ac2630491d37bb7aa7b5ff5e7dab29969485949ef40361136c10725dfc | ff38ddb04e9103b359d478921c24f91c375a3440d4be041510c9b743fb87fb57 |

</details>
