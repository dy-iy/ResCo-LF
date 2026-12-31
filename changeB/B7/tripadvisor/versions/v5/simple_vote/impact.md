# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1809 | 264 |
| LF 覆盖 | 11276 → 11243 | 1654 → 1640 |
| LF 新增 / 丢失覆盖 | 87 / 120 | 5 / 19 |
| 聚合输出 | 10405 → 10573 | 1525 → 1554 |
| 新增 / 丢失输出 | 553 / 385 | 77 / 48 |
| 预测变化样本 | 941 | 127 |
| 类别翻转 | 3 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1331 → 1003 | 197 → 139 |
| 概率变化样本 | 1145 | 156 |
| 最大概率差的均值 | 0.037998 | 0.035945 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 77.81% | 80.16% |
| 全量 Macro-F1 | 81.14% | 82.73% |

验证集：修复 70 · 退化 27 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_value_disappointment | 1073 | 169 |
| lf_neg_room_hygiene_lex | 703 | 87 |
| lf_neg_lukewarm_mixed_net | 180 | 28 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | a28094fafcd71b41cc8175653438c6851d69d758df088540954c6fb8be7a998b | d3fa78ff4692a0d51b1e1375720a649f4ff826c39d30d4828210d96e3eccf79b |
| results/lf_votes.csv | 7afc0ee1bbcc1f9fd6a23301eadb1e164922aecdc739e8bcd042ace207b69e7b | 9d50d6cd6a8e10b57a7b74dec561254df0a0975209e44fe7765f2e77fb359014 |
| simple_vote/weak_labels.csv | 85a7dd3c777b9fe7b9db600e4c898129e996f72a39adb0f4f6f242cd0edef669 | 1c4db50216103c57b9b27efdd5cafea80ff661bae057676ce1863cf7779766b1 |

</details>
