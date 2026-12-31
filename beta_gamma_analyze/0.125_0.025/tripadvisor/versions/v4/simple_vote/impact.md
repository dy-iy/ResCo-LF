# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1569 | 243 |
| LF 覆盖 | 11290 → 11168 | 1649 → 1616 |
| LF 新增 / 丢失覆盖 | 82 / 204 | 8 / 41 |
| 聚合输出 | 10798 → 10632 | 1573 → 1530 |
| 新增 / 丢失输出 | 251 / 417 | 36 / 79 |
| 预测变化样本 | 730 | 123 |
| 类别翻转 | 62 | 8 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 891 → 892 | 142 → 135 |
| 概率变化样本 | 908 | 150 |
| 最大概率差的均值 | 0.030959 | 0.034437 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.31% | 78.52% |
| 全量 Macro-F1 | 81.21% | 80.62% |

验证集：修复 19 · 退化 70 · 新增误标 25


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
| simple_vote/metrics.json | b10be19fd11fd7c6a803ca98677fd2bae5a20ef77c03c0c24b228ad74baec997 | 1c7cdde0601e613f81427260872f9cca0ffc8d4a5932780163986197b35c16b9 |
| results/lf_votes.csv | ef563ea3a7de5fc953abecc6733704fc5d471757ddc200d986c745682e8c09f4 | 2852919a6e5ce147355b7fee069215f8a7e1b6b97565dd41339227bf4cef236e |
| simple_vote/weak_labels.csv | 1c3cf0ca48deedd07a078e8c5a49c0ef5ddd97622caf6c35927124164f6bf666 | 947d29dd262a6704cc4a44b55d118c709e7b75f6831c8ceba35c1d4bbd7e1b5e |

</details>
