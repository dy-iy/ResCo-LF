# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 4109 | 577 |
| LF 覆盖 | 11240 → 10952 | 1622 → 1594 |
| LF 新增 / 丢失覆盖 | 162 / 450 | 38 / 66 |
| 聚合输出 | 10874 → 10521 | 1570 → 1528 |
| 新增 / 丢失输出 | 343 / 696 | 65 / 107 |
| 预测变化样本 | 1150 | 183 |
| 类别翻转 | 111 | 11 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 571 → 613 | 82 → 102 |
| 概率变化样本 | 1264 | 206 |
| 最大概率差的均值 | 0.047206 | 0.052113 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.60% | 79.40% |
| 全量 Macro-F1 | 75.82% | 79.67% |

验证集：修复 54 · 退化 76 · 新增误标 22


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_helpful_staff | 2620 | 350 |
| lf_pos_lexicon_net | 721 | 115 |
| lf_neg_lex_value_net | 414 | 63 |
| lf_neg_lex_room_condition_net | 537 | 83 |
| lf_neg_lex_service_attitude_net | 313 | 43 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cb242b3a9d92ca9d641d53e7cffaf2158054b3b132f05ed8c2f9d0afdf2c2c24 | 053cdb66fc4787dcb801745da89ad218fe7198dcc8be89ba527bd9db578b4cf8 |
| results/lf_votes.csv | f22a342a3d734493faa30a8f9b739c775db7fa48a596c1f426a8c702905dff91 | 00ab663daa4b30527697c32b3d0ac4830c59a76ffa841bc8502572ff5fa973ec |
| simple_vote/weak_labels.csv | 5b48b3aaf18d71a0abdd1992a438f1f4d2f930fb593ffc22211527fbddbce28d | ed16599a74f3c00539c70065f74e134881e9843f37d7652c033ce44aa10b1125 |

</details>
