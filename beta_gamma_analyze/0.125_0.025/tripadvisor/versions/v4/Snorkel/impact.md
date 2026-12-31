# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1569 | 243 |
| LF 覆盖 | 11290 → 11168 | 1649 → 1616 |
| LF 新增 / 丢失覆盖 | 82 / 204 | 8 / 41 |
| 聚合输出 | 11290 → 11168 | 1649 → 1616 |
| 新增 / 丢失输出 | 82 / 204 | 8 / 41 |
| 预测变化样本 | 520 | 83 |
| 类别翻转 | 234 | 34 |
| 投票未变但聚合预测变化 | 27 | 5 |
| LF 冲突 | 891 → 892 | 142 → 135 |
| 概率变化样本 | 7936 | 1175 |
| 最大概率差的均值 | 0.024606 | 0.025393 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 84.26% | 82.02% |
| 全量 Macro-F1 | 82.46% | 81.49% |

验证集：修复 16 · 退化 57 · 新增误标 26


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 241 | 35 |
| lf_pos_lexicon_net | 535 | 98 |
| lf_neg_facility_lexicon_balance | 464 | 70 |
| lf_neg_staff_attitude_balance | 349 | 56 |
| lf_neg_sleep_noise_balance | 280 | 32 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 4229ddab55cedcd2104571f2815ea765d039a7fc21d6df8a76b89b8f6f5d5920 | 9f5abf6ec5d0a0bc25a7b3902cf446eac8a68867d97246dae67fd05201721dee |
| results/lf_votes.csv | ef563ea3a7de5fc953abecc6733704fc5d471757ddc200d986c745682e8c09f4 | 2852919a6e5ce147355b7fee069215f8a7e1b6b97565dd41339227bf4cef236e |
| Snorkel/weak_labels.csv | 2d58b5d2a4a8cda1bad90a631500429ab8178ce7879559597f3204483a456b07 | d6402a1ce88518e3f30620993e879750f7c2edf412a19932d415b57c0150f7a7 |

</details>
