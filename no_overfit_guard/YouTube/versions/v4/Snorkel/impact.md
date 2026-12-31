# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 56 | 13 |
| LF 覆盖 | 979 → 990 | 91 → 97 |
| LF 新增 / 丢失覆盖 | 11 / 0 | 6 / 0 |
| 聚合输出 | 979 → 990 | 91 → 97 |
| 新增 / 丢失输出 | 11 / 0 | 6 / 0 |
| 预测变化样本 | 15 | 6 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 17 → 18 | 1 → 1 |
| 概率变化样本 | 528 | 71 |
| 最大概率差的均值 | 0.004105 | 0.019055 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 70.00% | 73.33% |
| 全量 Macro-F1 | 79.47% | 81.34% |

验证集：修复 4 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_search_direct_promo | 17 | 3 |
| lf_link_shortener_or_anchor | 12 | 3 |
| lf_comment_upvote_plea | 10 | 3 |
| lf_allcaps_checkout_shout | 18 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | eff73dddeca3f832c1e92e343bf9786bbbeb4121937832ce0af8764af22895f5 | 5bc43465cbe49d95c09275e09ca2e2d565b5a636ed279aed497cf6d6a217023d |
| results/lf_votes.csv | 00988b7833e84ce13e550ddb13bc75b2694a838a76babfe946f3578f5b228d95 | 2fbaaf19e7c4095b9b63b245ed481eaeb97a562693ac4a5d2fd2c359547e8d5b |
| Snorkel/weak_labels.csv | 708f6933a7e62f2283e38bfc392494a3a2d81781a8225e9cef5797b328b3594d | 4cbbdba7fdff5f7e9d27f0fffb584a59c218859ef76336df4baffd21f7759a08 |

</details>
