# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 2568 | 314 |
| LF 覆盖 | 717 → 2661 | 78 → 325 |
| LF 新增 / 丢失覆盖 | 1944 / 0 | 247 / 0 |
| 聚合输出 | 717 → 2661 | 78 → 325 |
| 新增 / 丢失输出 | 1944 / 0 | 247 / 0 |
| 预测变化样本 | 1967 | 250 |
| 类别翻转 | 23 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 151 | 0 → 15 |
| 概率变化样本 | 2661 | 325 |
| 最大概率差的均值 | 0.118851 | 0.115103 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.82% | 23.66% |
| 全量 Macro-F1 | 10.85% | 35.75% |

验证集：修复 190 · 退化 0 · 新增误标 60


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_praise | 1656 | 195 |
| lf_neg_lexicon_turn | 635 | 78 |
| lf_neg_not_enough_pattern | 213 | 28 |
| lf_neg_shortfall_pattern | 195 | 25 |
| lf_pos_craft_verdict | 170 | 23 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | abd37af5cb84e3e0ddd07a4bbb46568277b5474041eb2c2189c9bcaa71bae320 | 5583dd240f4cc7f4253f76bfbca385e5468f469016ddc159b26cdd9f22f02807 |
| results/lf_votes.csv | b4a1a8ed7be25a660818774da8ceffb544deaca7e0d82b69ffa73bf20d24eb3d | eb2f8e39d4e001bfe7f47a8bf038c090cd45d40b76f57996dfcdff03353d4c28 |
| Snorkel/weak_labels.csv | 73c69ec994fb024f3d0b8f5c808b290621efd92b53dede9c580ef19f2a7e7040 | a6720d807d9cef97abb40870186adb448abb37429f8c352c15dbb3da97e0cb85 |

</details>
