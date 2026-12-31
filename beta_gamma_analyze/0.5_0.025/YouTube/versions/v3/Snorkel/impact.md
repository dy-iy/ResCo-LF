# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 482 | 56 |
| LF 覆盖 | 864 → 1000 | 73 → 92 |
| LF 新增 / 丢失覆盖 | 136 / 0 | 19 / 0 |
| 聚合输出 | 864 → 1000 | 73 → 92 |
| 新增 / 丢失输出 | 136 / 0 | 19 / 0 |
| 预测变化样本 | 146 | 20 |
| 类别翻转 | 10 | 1 |
| 投票未变但聚合预测变化 | 6 | 1 |
| LF 冲突 | 1 → 22 | 1 → 1 |
| 概率变化样本 | 817 | 71 |
| 最大概率差的均值 | 0.050645 | 0.081440 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.50% | 73.33% |
| 全量 Macro-F1 | 71.28% | 81.79% |

验证集：修复 19 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 7 | 1 |
| lf_short_clean_exclamation_ham | 269 | 39 |
| lf_social_join_promo | 178 | 11 |
| lf_nostalgia_time_song | 11 | 3 |
| lf_like_begging_spam | 28 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 65c83f3fd5b3e45084fab370870f1fe512712a0c5234510d333a5b1be08e9776 | e7e47a4bab223f8aa330fc9b56c195a2c10875ce18c070845c87019c0c33b3d3 |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | e9bedc2f50039de43a4e620de8d437e0c0cbff40d23bd8cd423755a2ba5b318e |
| Snorkel/weak_labels.csv | d94484d483382640cf22ec8ac0f6a7bd5916224e9fb2bc5d0f4ee3dc5efafdbe | ca2df151693ce79456f3cc6ce92524c346472595035f1bce0294ec195d4b83af |

</details>
