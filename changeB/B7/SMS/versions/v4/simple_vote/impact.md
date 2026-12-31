# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 584 | 63 |
| LF 覆盖 | 2051 → 2308 | 250 → 282 |
| LF 新增 / 丢失覆盖 | 257 / 0 | 32 / 0 |
| 聚合输出 | 2033 → 2291 | 249 → 281 |
| 新增 / 丢失输出 | 259 / 1 | 32 / 0 |
| 预测变化样本 | 261 | 32 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 33 → 38 | 2 → 2 |
| 概率变化样本 | 266 | 32 |
| 最大概率差的均值 | 0.028714 | 0.032000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.20% | 55.60% |
| 全量 Macro-F1 | 76.21% | 79.61% |

验证集：修复 32 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_emotion_affection_balance_ham | 299 | 33 |
| lf_profanity_venting_ham | 97 | 10 |
| lf_plan_confirm_ham | 45 | 7 |
| lf_relational_care_phrase_ham | 266 | 24 |
| lf_mundane_self_action_ham | 75 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 7df4b289c2fe55fdfaa2eba1e0a14c175bbf30c3e83b69c34b4130c9f7cfa884 | 709b82cbdf3cfc9050a6fed5b8061525fab297a89e8fc3d6cf57724a787a0c49 |
| results/lf_votes.csv | a9608f86fddd23eae27e64c58fe9efd3474475d94e6e71a167ca20f46a11cafc | 4c08e9317725568628f2a29bb16e9d9cc7a43fba7de85885ad26ae70909f4e3b |
| simple_vote/weak_labels.csv | acf2937aad3cb21fb06c58da39f04316064578931ed287ccd3a069376feefef0 | 4925911a66f52ec0636550666eaeec3ba3b003c07330bfccaaf30af619187acf |

</details>
