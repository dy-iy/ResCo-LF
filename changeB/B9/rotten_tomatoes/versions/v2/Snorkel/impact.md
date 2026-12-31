# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 2434 | 280 |
| LF 覆盖 | 717 → 2532 | 78 → 291 |
| LF 新增 / 丢失覆盖 | 1849 / 34 | 217 / 4 |
| 聚合输出 | 717 → 2532 | 78 → 291 |
| 新增 / 丢失输出 | 1849 / 34 | 217 / 4 |
| 预测变化样本 | 1922 | 225 |
| 类别翻转 | 39 | 4 |
| 投票未变但聚合预测变化 | 18 | 1 |
| LF 冲突 | 8 → 31 | 0 → 5 |
| 概率变化样本 | 2566 | 295 |
| 最大概率差的均值 | 0.118016 | 0.107669 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.82% | 21.88% |
| 全量 Macro-F1 | 10.85% | 33.18% |

验证集：修复 173 · 退化 2 · 新增误标 48


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_critical_praise | 4 | 2 |
| lf_positive_audience_appeal | 17 | 5 |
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
| Snorkel/metrics.json | abd37af5cb84e3e0ddd07a4bbb46568277b5474041eb2c2189c9bcaa71bae320 | b70a1dc5139702ca3db7fd68c4b5b869acc08bdbc9866eb7cacfa15b4ba79ac5 |
| results/lf_votes.csv | b4a1a8ed7be25a660818774da8ceffb544deaca7e0d82b69ffa73bf20d24eb3d | 9d98865a23fb82c882fa271c754013b1cd489c6586965ab80b16031994607f9d |
| Snorkel/weak_labels.csv | 73c69ec994fb024f3d0b8f5c808b290621efd92b53dede9c580ef19f2a7e7040 | cefc746caad2c6966e8b4478b7964e4681be85049649409d6fbcdae85436e728 |

</details>
