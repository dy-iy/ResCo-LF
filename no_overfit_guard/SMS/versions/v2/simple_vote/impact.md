# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 2252 | 245 |
| LF 覆盖 | 266 → 2348 | 30 → 255 |
| LF 新增 / 丢失覆盖 | 2082 / 0 | 225 / 0 |
| 聚合输出 | 266 → 2334 | 30 → 252 |
| 新增 / 丢失输出 | 2068 / 0 | 222 / 0 |
| 预测变化样本 | 2068 | 222 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 14 | 0 → 3 |
| 概率变化样本 | 2068 | 222 |
| 最大概率差的均值 | 0.226209 | 0.222000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.80% | 49.60% |
| 全量 Macro-F1 | 24.15% | 70.72% |

验证集：修复 219 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_personal_convo | 1759 | 187 |
| lf_spam_premium_shortcode | 301 | 31 |
| lf_spam_link_promo | 149 | 19 |
| lf_ham_placeholder | 187 | 18 |
| lf_ok_ack | 20 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 391fb2b0b31a4ee25cce7348b575181225d6f798a7a8db9a473b78ca85902022 | 666749e7cf566d5ec375f24328c98588ab2da01cbce46a8644f9e8eb744ae8e6 |
| results/lf_votes.csv | 4419c3ace81edd693fd8a1a9be4e312190e756a7cfdc116d3d2c14eaf433655e | 602cb6e143e03255aa3f9cb5dd47df00cc379c81329e014c6eb08736c6241afa |
| simple_vote/weak_labels.csv | 7602264fb0a99930305d752fb5d0e547590bd4aed18f22fc3a519a425b605a7b | 60466cbac9c64a6ce89c429bf662a6bc30c9bd035730042bab5d579efe7b54ec |

</details>
