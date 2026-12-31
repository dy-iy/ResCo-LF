# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1843 | 289 |
| LF 覆盖 | 11388 → 11428 | 1656 → 1659 |
| LF 新增 / 丢失覆盖 | 90 / 50 | 13 / 10 |
| 聚合输出 | 10806 → 10798 | 1570 → 1568 |
| 新增 / 丢失输出 | 310 / 318 | 47 / 49 |
| 预测变化样本 | 645 | 97 |
| 类别翻转 | 17 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1115 → 1341 | 163 → 199 |
| 概率变化样本 | 948 | 142 |
| 最大概率差的均值 | 0.024681 | 0.025723 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.44% | 79.40% |
| 全量 Macro-F1 | 81.50% | 81.18% |

验证集：修复 20 · 退化 39 · 新增误标 28


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 149 | 23 |
| lf_neg_value_standard_complaint | 141 | 24 |
| lf_neg_negated_praise_context | 1266 | 197 |
| lf_neg_reservation_mismatch | 110 | 20 |
| lf_neg_lexicon_balance_v2 | 381 | 65 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 3a24e8d21c92e4ef81b8614f7af6c35e67b535d15063cd125c52d658ea7baa8a | 840f7b0273ebb212fc50ea48bf646a028256665d56abb3e9b18bc9cdba2f0771 |
| results/lf_votes.csv | d96e1898bac4b65c7b03fc6e99ca314a14761a6c4ecd885f265a36c437d275fc | feb26a2ac5fdbcfa2d010676df83e78032526ede013b7a816ec13779d837d156 |
| simple_vote/weak_labels.csv | 1fbb92b849c9dac4a402002f801eed535f24e0452f511e2540f517451476c092 | db0d0d6515b0d2fbed77e5048f6bd6eb51bf122f97a3d990d7af384922d49464 |

</details>
