# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 226 | 32 |
| LF 覆盖 | 1000 → 1041 | 92 → 101 |
| LF 新增 / 丢失覆盖 | 41 / 0 | 9 / 0 |
| 聚合输出 | 980 → 1021 | 91 → 100 |
| 新增 / 丢失输出 | 42 / 1 | 9 / 0 |
| 预测变化样本 | 43 | 9 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 22 → 23 | 1 → 1 |
| 概率变化样本 | 43 | 9 |
| 最大概率差的均值 | 0.012554 | 0.037500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 75.00% | 82.50% |
| 全量 Macro-F1 | 84.29% | 89.42% |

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
| simple_vote/metrics.json | 59da118124338a5b1b163c53e6a613eb42b68589929c5af1436b9cd2b11d4e02 | 001b437788cb51c9f3e3bc2482ee4289128e53ecb121f77a3cab41eabf261807 |
| results/lf_votes.csv | e9bedc2f50039de43a4e620de8d437e0c0cbff40d23bd8cd423755a2ba5b318e | 1e939b4f78ecb8226fd57bd69ed5fb8256a803060bfbe1d8555d97c172e3a80d |
| simple_vote/weak_labels.csv | a27c90247ca00d82023c852dcd8f112a5af29a47334e4854fb94583740062766 | 3efb8c68c9317acc78134fc4586fa15445ebfda7eae8c419ad9c7218e70e8b5a |

</details>
