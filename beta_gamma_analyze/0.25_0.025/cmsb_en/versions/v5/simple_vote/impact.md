# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 67 | 17 |
| LF 覆盖 | 839 → 879 | 114 → 125 |
| LF 新增 / 丢失覆盖 | 42 / 2 | 12 / 1 |
| 聚合输出 | 820 → 864 | 113 → 125 |
| 新增 / 丢失输出 | 47 / 3 | 13 / 1 |
| 预测变化样本 | 50 | 14 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 19 → 16 | 2 → 1 |
| 概率变化样本 | 50 | 14 |
| 最大概率差的均值 | 0.013531 | 0.026923 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.15% | 40.77% |
| 全量 Macro-F1 | 47.61% | 53.25% |

验证集：修复 12 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_hashtag_banter | 6 | 3 |
| lf_new_sexist_notsexist_feminist_hostility | 45 | 8 |
| lf_new_nonsexist_reasoned_no_gender | 4 | 2 |
| lf_new_sexist_women_unfunny_neg | 7 | 3 |
| lf_new_nonsexist_respect_anti_mistreat | 5 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | b6dc2c0b0c3e8a050a4189180f5233fd0c362789ff7d51d10c8d88d578e0aed7 | 060329a6932a6405d0c85d08d22212b8a00e3d1b8a36f344d06f6e3c4c41f7bb |
| results/lf_votes.csv | 7442cc8d7d95f3ddf9430aab58d8011d7837f2188f56581afcae1ac944d02448 | 5909e980962d392539dae8d2c21490473e6d5eee56ba690ebc94f86e6327be6d |
| simple_vote/weak_labels.csv | d45e9443326033fc309e99ed4f8998cefa5cb56f0f9f081d9a467cd17c77fc2d | e0d4719811b6523a8061fd437e906242c9950071244a95efecea44d16b9e28de |

</details>
