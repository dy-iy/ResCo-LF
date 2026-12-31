# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 311 | 49 |
| LF 覆盖 | 2189 → 2377 | 332 → 353 |
| LF 新增 / 丢失覆盖 | 218 / 30 | 31 / 10 |
| 聚合输出 | 2170 → 2354 | 329 → 348 |
| 新增 / 丢失输出 | 224 / 40 | 31 / 12 |
| 预测变化样本 | 265 | 43 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 20 → 25 | 3 → 5 |
| 概率变化样本 | 266 | 43 |
| 最大概率差的均值 | 0.009476 | 0.010750 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 15.05% | 15.85% |
| 全量 Macro-F1 | 28.09% | 29.35% |

验证集：修复 24 · 退化 8 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_gender_roles | 3 | 0 |
| lf_not_sexist_url_gender_no_insult | 66 | 14 |
| lf_sexist_class_generalization | 70 | 13 |
| lf_not_sexist_question_clarify | 175 | 22 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6ff40ed732b4fc6ef2f4446a70e2849fbd5139e758123ce42f9cec5c9878d2cf | 0806e31b9fa52d013cb9024711991d707250e287a2d0e02f55cdb788d0161090 |
| results/lf_votes.csv | 9c5a9e0b708484e1e7e57ba3805a8cd27b2f201b4335c956fc817242174c4d8b | a3bef430265a73180def0220993f9a2ad59882365fba3799a35b7726a0b47c96 |
| simple_vote/weak_labels.csv | ef8502826f02a05fb50f5556a2619dea93de1c2abb59bcbe8634df85923b57a0 | a26153eb17327e8aad6437ada7e3f8749c429c3c07045a5739695446ff31f99f |

</details>
