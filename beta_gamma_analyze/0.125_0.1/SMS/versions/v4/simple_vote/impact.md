# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1295 | 140 |
| LF 覆盖 | 2209 → 2794 | 261 → 318 |
| LF 新增 / 丢失覆盖 | 585 / 0 | 57 / 0 |
| 聚合输出 | 2200 → 2770 | 260 → 317 |
| 新增 / 丢失输出 | 586 / 16 | 58 / 1 |
| 预测变化样本 | 604 | 59 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 20 → 41 | 1 → 2 |
| 概率变化样本 | 607 | 59 |
| 最大概率差的均值 | 0.066269 | 0.058333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 51.80% | 63.20% |
| 全量 Macro-F1 | 78.71% | 85.65% |

验证集：修复 57 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_question_personal_nodigit | 865 | 90 |
| lf_spam_adult_ring_cost | 6 | 4 |
| lf_ham_im_statement | 454 | 47 |
| lf_ham_just_social | 85 | 15 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4892d363040a17f9511a19007fb930061c40f8a3f4d0c7b26f9a9c1af04dc199 | f3d6f21d1a87169e6134fbe9fc09e2402625192903e161ab3d317b4631376576 |
| results/lf_votes.csv | d0c8c9d2f6ad747fcbd362a6044b11ae5a863216c1943201a050f0f895b850b5 | 1b8cccd26a423f66a635769f60b2165085e918731304149b50c2bea0fd90d17f |
| simple_vote/weak_labels.csv | a0212d7f29493a4f0c1401cb820dff3a7664414cac61ec65a67b4a11696ea199 | 785b8ac50e0f9b1f3e413bfaf69e532a3b0c6911dce725c39e1972aad47324a3 |

</details>
