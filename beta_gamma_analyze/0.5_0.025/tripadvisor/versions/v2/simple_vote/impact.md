# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 10807 | 1566 |
| LF 覆盖 | 5290 → 11240 | 753 → 1622 |
| LF 新增 / 丢失覆盖 | 5950 / 0 | 869 / 0 |
| 聚合输出 | 5176 → 10874 | 742 → 1570 |
| 新增 / 丢失输出 | 5974 / 276 | 870 / 42 |
| 预测变化样本 | 6261 | 913 |
| 类别翻转 | 11 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 134 → 571 | 13 → 82 |
| 概率变化样本 | 6351 | 929 |
| 最大概率差的均值 | 0.243660 | 0.249690 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.47% | 80.60% |
| 全量 Macro-F1 | 50.67% | 75.82% |

验证集：修复 794 · 退化 23 · 新增误标 77


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommend_or_return | 8 | 3 |
| lf_pos_lexicon_net | 9863 | 1429 |
| lf_neg_lexicon_net | 778 | 117 |
| lf_neg_tired_room | 511 | 68 |
| lf_neg_service_failure | 122 | 26 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 73c696266386d4129dbbd66dcdcbd50bd626f3f3deb2bdb8cb3f44b4fb9b4e75 | cb242b3a9d92ca9d641d53e7cffaf2158054b3b132f05ed8c2f9d0afdf2c2c24 |
| results/lf_votes.csv | ce49a2c0762fa182b8eba090462014801616f184e40c44ba537f6428629fa789 | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 |
| simple_vote/weak_labels.csv | 79da520d3400dffdf337abc79d5f9275f24b2815521116bbfbcad8900ed8d306 | 5b48b3aaf18d71a0abdd1992a438f1f4d2f930fb593ffc22211527fbddbce28d |

</details>
