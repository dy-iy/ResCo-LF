# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 503 | 42 |
| LF 覆盖 | 864 → 1128 | 73 → 89 |
| LF 新增 / 丢失覆盖 | 264 / 0 | 16 / 0 |
| 聚合输出 | 864 → 1128 | 73 → 89 |
| 新增 / 丢失输出 | 264 / 0 | 16 / 0 |
| 预测变化样本 | 273 | 17 |
| 类别翻转 | 9 | 1 |
| 投票未变但聚合预测变化 | 9 | 1 |
| LF 冲突 | 1 → 23 | 1 → 2 |
| 概率变化样本 | 942 | 68 |
| 最大概率差的均值 | 0.059439 | 0.062378 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.50% | 70.83% |
| 全量 Macro-F1 | 71.28% | 80.41% |

验证集：修复 16 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_chant_or_name_ham | 215 | 28 |
| lf_song_age_nostalgia | 16 | 3 |
| lf_follow_subscribe_plea | 156 | 7 |
| lf_comment_vote_begging | 29 | 4 |
| lf_link_only_promo | 96 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 65c83f3fd5b3e45084fab370870f1fe512712a0c5234510d333a5b1be08e9776 | bbc6d3b9a1ecdef622f7bc778287ce7c1360178a4e5d13c07399136b8b7095db |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | cc3f6285c7477161748a8428fd0fd64a77dcf253a665541602ae6a7bafe8313e |
| Snorkel/weak_labels.csv | d94484d483382640cf22ec8ac0f6a7bd5916224e9fb2bc5d0f4ee3dc5efafdbe | 355a8f819a840bbd3033f63fbf6106a80c643d76a9530efaac37cbe691f077da |

</details>
