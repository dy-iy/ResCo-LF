# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 226 | 32 |
| LF 覆盖 | 1000 → 1041 | 92 → 101 |
| LF 新增 / 丢失覆盖 | 41 / 0 | 9 / 0 |
| 聚合输出 | 1000 → 1041 | 92 → 101 |
| 新增 / 丢失输出 | 41 / 0 | 9 / 0 |
| 预测变化样本 | 43 | 9 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 22 → 23 | 1 → 1 |
| 概率变化样本 | 595 | 56 |
| 最大概率差的均值 | 0.019776 | 0.046554 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 73.33% | 80.83% |
| 全量 Macro-F1 | 81.79% | 87.08% |

验证集：修复 9 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_subscribe_solicit_spam | 135 | 10 |
| lf_song_emotion_comment_ham | 91 | 20 |
| lf_search_directive_spam | 2 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | e7e47a4bab223f8aa330fc9b56c195a2c10875ce18c070845c87019c0c33b3d3 | 9dff437b86d0f1431d8350914f329f25da26b3a5bc541952011cba0ea0f94431 |
| results/lf_votes.csv | e9bedc2f50039de43a4e620de8d437e0c0cbff40d23bd8cd423755a2ba5b318e | 1e939b4f78ecb8226fd57bd69ed5fb8256a803060bfbe1d8555d97c172e3a80d |
| Snorkel/weak_labels.csv | ca2df151693ce79456f3cc6ce92524c346472595035f1bce0294ec195d4b83af | 01957e76d789738fab90794a719a28d933ff52190edf5232a1baf2e5590bd93f |

</details>
