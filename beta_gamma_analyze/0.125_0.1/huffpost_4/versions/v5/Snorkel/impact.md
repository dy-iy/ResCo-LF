# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1546 | 235 |
| LF 覆盖 | 5706 → 6200 | 827 → 906 |
| LF 新增 / 丢失覆盖 | 494 / 0 | 79 / 0 |
| 聚合输出 | 5706 → 6200 | 827 → 906 |
| 新增 / 丢失输出 | 494 / 0 | 79 / 0 |
| 预测变化样本 | 539 | 82 |
| 类别翻转 | 45 | 3 |
| 投票未变但聚合预测变化 | 13 | 0 |
| LF 冲突 | 283 → 318 | 35 → 42 |
| 概率变化样本 | 4831 | 705 |
| 最大概率差的均值 | 0.057817 | 0.061670 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.10% | 44.12% |
| 全量 Macro-F1 | 55.29% | 58.88% |

验证集：修复 76 · 退化 1 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_result_roster_lex | 879 | 144 |
| lf_world_outbreak_disaster_lex | 206 | 27 |
| lf_business_career_advice_lex | 109 | 13 |
| lf_scitech_discovery_research_lex | 361 | 52 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 61018ff238e6cdeca8389a56db660a5109fb9c30b398fbe5cbe18e81302f5565 | ce26af88eccf3d184040ebfb98985c9cbf9c66b897dfc937d11ced4ff024d93d |
| results/lf_votes.csv | f722615841e7713fb38a798112f46232920e8021c08b778a09c691d921a6df70 | 1d4d173a2d1aa6034afbd6c11b07bb38630e3c5477758dd28e90dd7a7f53caa6 |
| Snorkel/weak_labels.csv | 12fa1142145e4dc93e6ea302b5e4ef8e1a901609b40a1769ccaf2e32c0e79f9c | 3e83bd7edc5974635a4da80d4b768e858ecdd533c9286bdba712fd6472dfea68 |

</details>
