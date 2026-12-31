# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 5281 | 748 |
| LF 覆盖 | 3079 → 6452 | 417 → 921 |
| LF 新增 / 丢失覆盖 | 3373 / 0 | 504 / 0 |
| 聚合输出 | 3077 → 6445 | 415 → 918 |
| 新增 / 丢失输出 | 3372 / 4 | 503 / 0 |
| 预测变化样本 | 3376 | 503 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 44 | 3 → 4 |
| 概率变化样本 | 3402 | 504 |
| 最大概率差的均值 | 0.149349 | 0.157043 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.84% | 57.24% |
| 全量 Macro-F1 | 57.80% | 79.33% |

验证集：修复 503 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_conversational_reaction | 2738 | 359 |
| lf_link_gadget_claim_spam | 8 | 5 |
| lf_search_web_pitch_spam | 89 | 5 |
| lf_device_vehicle_discussion | 2484 | 359 |
| lf_casual_laughter_banter | 1295 | 219 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 585e41ed414ce32be1a727555ff7014bc3f1a288c3494a9585fe936c13bc39d7 | 9010f63efe6a9806d5eb4b518ac11c602cf5be148309fd23dd9e9438cde4d83f |
| results/lf_votes.csv | 9641486796d476ee761b961035c61f6b2800da499f48fbd4e9223b5fbd9958ed | a85b5ad76e798f00756bdc87ea7e685e096b61e714d5912198db65e32931ecad |
| simple_vote/weak_labels.csv | d53f6daa4cd68a841bc297004f6131d81b587ce4041ed684fde8b43737cf7b41 | 2c00282f0f615a48b77ec616e5409767f1bffd0fec5ae9c49a21bc7604348698 |

</details>
