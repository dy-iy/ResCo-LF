# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 10064 | 1484 |
| LF 覆盖 | 5290 → 10723 | 753 → 1574 |
| LF 新增 / 丢失覆盖 | 5502 / 69 | 827 / 6 |
| 聚合输出 | 5176 → 10361 | 742 → 1521 |
| 新增 / 丢失输出 | 5434 / 249 | 809 / 30 |
| 预测变化样本 | 5691 | 842 |
| 类别翻转 | 8 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 134 → 483 | 13 → 74 |
| 概率变化样本 | 5768 | 858 |
| 最大概率差的均值 | 0.223232 | 0.232832 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.47% | 79.78% |
| 全量 Macro-F1 | 50.67% | 75.16% |

验证集：修复 769 · 退化 13 · 新增误标 43


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 334 | 44 |
| lf_pos_overall_lexicon | 9232 | 1369 |
| lf_neg_overall_lexicon | 420 | 60 |
| lf_neg_value_service_phrase | 664 | 97 |
| lf_neg_dissatisfied_verdict | 203 | 28 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 73c696266386d4129dbbd66dcdcbd50bd626f3f3deb2bdb8cb3f44b4fb9b4e75 | 49f2169e6c86f0cc5ec19627af801725ef8b681b75961e860475316f46755e4f |
| results/lf_votes.csv | ce49a2c0762fa182b8eba090462014801616f184e40c44ba537f6428629fa789 | 7e77eeea85af1001f146e406b92fcf439bdfe21c54c436c761d05cfbbbfaffe8 |
| simple_vote/weak_labels.csv | 79da520d3400dffdf337abc79d5f9275f24b2815521116bbfbcad8900ed8d306 | 9fb56cd6cc8e3a000604d25c833fa97a965c38f073c03fa411ebf8832b49f921 |

</details>
