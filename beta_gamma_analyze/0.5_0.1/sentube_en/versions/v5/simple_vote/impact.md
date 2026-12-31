# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 151 | 39 |
| LF 覆盖 | 4979 → 5019 | 720 → 736 |
| LF 新增 / 丢失覆盖 | 43 / 3 | 17 / 1 |
| 聚合输出 | 4972 → 4999 | 719 → 736 |
| 新增 / 丢失输出 | 43 / 16 | 18 / 1 |
| 预测变化样本 | 59 | 19 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 11 → 25 | 1 → 0 |
| 概率变化样本 | 62 | 19 |
| 最大概率差的均值 | 0.002688 | 0.005930 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.76% | 45.88% |
| 全量 Macro-F1 | 75.52% | 78.55% |

验证集：修复 18 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_price_purchase_spam | 33 | 3 |
| lf_video_production_critique | 65 | 20 |
| lf_media_identification_query | 46 | 14 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 32b1c626de9fa4188f072b67f2a9ee2dd45e277bc7af716ce5b3b3a17a350da2 | 2b68c8a4810de4e0da2a97a7f5f20fc996aaded639012b3cae3774bec134c7eb |
| results/lf_votes.csv | bc3b5b31e91034f931a42114853df6a36f59d4460a2a7a17accc086d46aee7e4 | 2f584acd4fe089f4547ad867cf9b44c5fc6641fdffeb3f1dcfcc699314a6b24c |
| simple_vote/weak_labels.csv | b1f0afe310db659ab87a83adad9886bd818efc33105a39b98fabcea21030c6fe | d0cc4f28573b2353951e05a4b79c12fc3bd29bb9f7b369357ba33b0d74ed13be |

</details>
