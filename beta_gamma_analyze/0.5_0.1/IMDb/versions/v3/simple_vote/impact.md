# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 11223 | 1370 |
| LF 覆盖 | 10345 → 13377 | 1293 → 1657 |
| LF 新增 / 丢失覆盖 | 3351 / 319 | 396 / 32 |
| 聚合输出 | 10066 → 12866 | 1251 → 1576 |
| 新增 / 丢失输出 | 3478 / 678 | 416 / 91 |
| 预测变化样本 | 4338 | 541 |
| 类别翻转 | 182 | 34 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 487 → 951 | 72 → 137 |
| 概率变化样本 | 4638 | 574 |
| 最大概率差的均值 | 0.113569 | 0.114528 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.64% | 56.12% |
| 全量 Macro-F1 | 57.56% | 68.80% |

验证集：修复 367 · 退化 55 · 新增误标 83


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 1064 | 125 |
| lf_pos_net_tail | 997 | 133 |
| lf_neg_lexicon_long | 5286 | 697 |
| lf_pos_lexicon_long | 4370 | 511 |
| lf_pos_endorse_emotion | 1996 | 214 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | dddc221f58766f5cccc5e98f9c5c789043d2ee551012acb90a15780c8af4f88d | d7e1cf8bfcb1dd16db0673842b04a30ca5a504614a8fe15e7171d8c0437dc657 |
| results/lf_votes.csv | 11a54c69b4d332a4017702642bc9a041a290d68edfbba8d06f5ac89b5e8e85e6 | 299229d956520f52e182ff7d7eaa06d8b81b1aba7937205e34d447da4d4dd7cf |
| simple_vote/weak_labels.csv | 7f2c5be1d8d89ea10771fa9425182bf689439f7ecc389ce9cdb1f21ab9a501e9 | f48b41da18c745f4cdee3f20378aeb708831ea1ef5ed9458e6418fe85898a03a |

</details>
