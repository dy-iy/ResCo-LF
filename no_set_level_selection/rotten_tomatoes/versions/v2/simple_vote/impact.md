# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 2568 | 314 |
| LF 覆盖 | 717 → 2661 | 78 → 325 |
| LF 新增 / 丢失覆盖 | 1944 / 0 | 247 / 0 |
| 聚合输出 | 709 → 2552 | 78 → 312 |
| 新增 / 丢失输出 | 1862 / 19 | 236 / 2 |
| 预测变化样本 | 1881 | 239 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 151 | 0 → 15 |
| 概率变化样本 | 1907 | 239 |
| 最大概率差的均值 | 0.110671 | 0.112050 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.82% | 24.04% |
| 全量 Macro-F1 | 10.85% | 36.94% |

验证集：修复 194 · 退化 0 · 新增误标 43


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
| simple_vote/metrics.json | 28f19297a17e90b87b6f67a4243977d63f3f3f0f7c29e880e607fccfb47c562b | 4ef000a3542e2156a5d9b9156c832f87a25a56017afaba61a4db7fe503315eea |
| results/lf_votes.csv | b4a1a8ed7be25a660818774da8ceffb544deaca7e0d82b69ffa73bf20d24eb3d | eb2f8e39d4e001bfe7f47a8bf038c090cd45d40b76f57996dfcdff03353d4c28 |
| simple_vote/weak_labels.csv | bff0e27506a3b336e92e68427d29e74afea879853cc33b788068daa957653e50 | f0888395fdc9d74b0a31d1b5a8202333ed0b774bbff9b579bd28458ddffaaecd |

</details>
