# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 2423 | 279 |
| LF 覆盖 | 717 → 2539 | 78 → 292 |
| LF 新增 / 丢失覆盖 | 1849 / 27 | 217 / 3 |
| 聚合输出 | 709 → 2510 | 78 → 288 |
| 新增 / 丢失输出 | 1838 / 37 | 214 / 4 |
| 预测变化样本 | 1880 | 220 |
| 类别翻转 | 5 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 36 | 0 → 5 |
| 概率变化样本 | 1884 | 221 |
| 最大概率差的均值 | 0.110574 | 0.104538 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.82% | 21.69% |
| 全量 Macro-F1 | 10.85% | 32.96% |

验证集：修复 171 · 退化 2 · 新增误标 45


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_critical_pan | 45 | 6 |
| lf_pos_lexicon_balance | 1612 | 186 |
| lf_neg_lexicon_balance | 592 | 62 |
| lf_pos_acclaim_pattern | 314 | 44 |
| lf_neg_comedy_weak | 27 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 28f19297a17e90b87b6f67a4243977d63f3f3f0f7c29e880e607fccfb47c562b | bdf5760903f19b0d10e6d2e003ebf3500b0db07b41f0133409ebaeee58371631 |
| results/lf_votes.csv | b4a1a8ed7be25a660818774da8ceffb544deaca7e0d82b69ffa73bf20d24eb3d | 17bad805c5c3c22e14f8e0a544a975139231ab1144c6d68c695e27a2967b3d3c |
| simple_vote/weak_labels.csv | bff0e27506a3b336e92e68427d29e74afea879853cc33b788068daa957653e50 | 6bd4256b0b8458123d2447082d846b96f6aa39596893f9f229925df38fcb99e6 |

</details>
