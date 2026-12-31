# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 241 | 74 |
| LF 覆盖 | 699 → 776 | 225 → 244 |
| LF 新增 / 丢失覆盖 | 89 / 12 | 19 / 0 |
| 聚合输出 | 698 → 772 | 224 → 243 |
| 新增 / 丢失输出 | 90 / 16 | 20 / 1 |
| 预测变化样本 | 106 | 21 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 5 | 2 → 3 |
| 概率变化样本 | 108 | 22 |
| 最大概率差的均值 | 0.042463 | 0.034903 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 72.08% | 77.60% |
| 全量 Macro-F1 | 83.94% | 87.22% |

验证集：修复 18 · 退化 1 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_market_mechanics_discussion | 65 | 18 |
| lf_banter_thread_no_promo | 62 | 26 |
| lf_long_chatter_no_pitch | 142 | 47 |
| lf_video_reference_qa_no_promo | 32 | 13 |
| lf_position_chat_without_solicitation | 19 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0e5482969850d1ec70b678e525724530d319b70ec00aaefd587425b1ea11d256 | 873787f4e4c056d481322ad3da21f3545429c9433b5059dec997765be124b6c5 |
| results/lf_votes.csv | bbf5fd6f5a439e22caf58fc81c905ba6327156e4d5665c0c4d723b4962e07d8b | 91194b09e1ddc74ca029b12aca7bf5c72356085d12995c05d34e5d2f50779fb1 |
| simple_vote/weak_labels.csv | 55041d6ee818d8f40cd324a302ee63adc712e0fb18651e87be3c5c8dcb0b111d | 32447eae3ba96399dd1dae2938ae66801930cff5e343f924787f097ffe93f7e7 |

</details>
