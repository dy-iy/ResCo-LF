# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1346 | 146 |
| LF 覆盖 | 2308 → 2792 | 282 → 325 |
| LF 新增 / 丢失覆盖 | 484 / 0 | 43 / 0 |
| 聚合输出 | 2291 → 2773 | 281 → 323 |
| 新增 / 丢失输出 | 487 / 5 | 43 / 1 |
| 预测变化样本 | 492 | 45 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 38 → 45 | 2 → 4 |
| 概率变化样本 | 498 | 45 |
| 最大概率差的均值 | 0.053781 | 0.045333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.60% | 64.40% |
| 全量 Macro-F1 | 79.61% | 84.52% |

验证集：修复 44 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_self_state_update_ham | 702 | 75 |
| lf_backchannel_continuation_ham | 572 | 71 |
| lf_reflective_opinion_ham | 360 | 29 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 709b82cbdf3cfc9050a6fed5b8061525fab297a89e8fc3d6cf57724a787a0c49 | 36732c3c87234fc0d67fa231e3644b0008817b929d010f53a4f8f44c644ecfa7 |
| results/lf_votes.csv | 4c08e9317725568628f2a29bb16e9d9cc7a43fba7de85885ad26ae70909f4e3b | 18d85583efafd5075c306c3e66d8aa707e045689c97c2476356968692856dd9e |
| simple_vote/weak_labels.csv | 4925911a66f52ec0636550666eaeec3ba3b003c07330bfccaaf30af619187acf | 1949031de398cd43c13acb3c60058354edf787bc97c5fe875f1270e9062af2e7 |

</details>
