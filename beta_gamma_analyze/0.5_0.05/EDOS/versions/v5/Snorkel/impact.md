# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 530 | 97 |
| LF 覆盖 | 4503 → 4704 | 678 → 696 |
| LF 新增 / 丢失覆盖 | 292 / 91 | 40 / 22 |
| 聚合输出 | 4503 → 4704 | 678 → 696 |
| 新增 / 丢失输出 | 292 / 91 | 40 / 22 |
| 预测变化样本 | 392 | 63 |
| 类别翻转 | 9 | 1 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 92 → 95 | 22 → 16 |
| 概率变化样本 | 4795 | 718 |
| 最大概率差的均值 | 0.007159 | 0.008496 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.40% | 29.30% |
| 全量 Macro-F1 | 31.99% | 32.76% |

验证集：修复 33 · 退化 15 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_dehumanizing_description | 30 | 10 |
| lf_new_class0_generic_profanity | 134 | 32 |
| lf_new_class0_relationship_advice_conversation | 304 | 49 |
| lf_new_class1_women_negative_essence | 71 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 1451bb9a963f44a48886b4685b0d02c34bbb1e3bbdb956a070f28e9a4a1f2f97 | d3a4888eb4e8075bd166dcee2abec3e58e50782cc49a98d279b047342962de7e |
| results/lf_votes.csv | 9b9a2de7cb0ab9d6ed21a66e4c3a1cee6aabd1e5d146779814e83f5f585411d8 | aa3085c782dc7b42406a68031455003b699c34e44c68efbc3b267158765b134c |
| Snorkel/weak_labels.csv | c413f80221642b13e0261cdfc54deb85cb90e24ac38cf72d2e5066328154b430 | 6fc56167abadc6a3987e1258a9edf3d5a1579dd504740e0516a86d76a7920b06 |

</details>
