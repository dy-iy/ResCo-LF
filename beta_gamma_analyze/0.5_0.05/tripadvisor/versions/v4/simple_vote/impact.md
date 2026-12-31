# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 815 | 113 |
| LF 覆盖 | 11314 → 11388 | 1650 → 1656 |
| LF 新增 / 丢失覆盖 | 74 / 0 | 6 / 0 |
| 聚合输出 | 10754 → 10806 | 1571 → 1570 |
| 新增 / 丢失输出 | 98 / 46 | 8 / 9 |
| 预测变化样本 | 145 | 17 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1046 → 1115 | 153 → 163 |
| 概率变化样本 | 188 | 22 |
| 最大概率差的均值 | 0.005711 | 0.004556 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.44% | 80.44% |
| 全量 Macro-F1 | 81.06% | 81.50% |

验证集：修复 6 · 退化 6 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_late_contrast_lexicon | 437 | 64 |
| lf_neg_booking_failure_pattern | 107 | 21 |
| lf_neg_food_resort_balance | 555 | 73 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e0ce78d62047f2d4af9e73a5ed6a29e8b8ec58ea9697d7d548379fc2149ede7a | 3a24e8d21c92e4ef81b8614f7af6c35e67b535d15063cd125c52d658ea7baa8a |
| results/lf_votes.csv | 5e5db7bb6219ce39544f451ea27e34b815352015ec267d4dc1d694b726519115 | d96e1898bac4b65c7b03fc6e99ca314a14761a6c4ecd885f265a36c437d275fc |
| simple_vote/weak_labels.csv | be5181717996b7d5c09a88e7d788184eba1e370af714c40d12ae5d7fba9ac738 | 1fbb92b849c9dac4a402002f801eed535f24e0452f511e2540f517451476c092 |

</details>
