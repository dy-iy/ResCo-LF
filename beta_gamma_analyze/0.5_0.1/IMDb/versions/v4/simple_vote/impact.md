# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 8346 | 1053 |
| LF 覆盖 | 13377 → 14643 | 1657 → 1830 |
| LF 新增 / 丢失覆盖 | 1300 / 34 | 176 / 3 |
| 聚合输出 | 12866 → 14077 | 1576 → 1753 |
| 新增 / 丢失输出 | 1471 / 260 | 199 / 22 |
| 预测变化样本 | 1740 | 224 |
| 类别翻转 | 9 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 951 → 1249 | 137 → 167 |
| 概率变化样本 | 2046 | 257 |
| 最大概率差的均值 | 0.042591 | 0.043249 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.12% | 61.92% |
| 全量 Macro-F1 | 68.80% | 72.80% |

验证集：修复 158 · 退化 13 · 新增误标 44


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_lexicon_long | 138 | 12 |
| lf_neg_tail_reversal_lex | 3811 | 497 |
| lf_neg_quality_defect_lex | 825 | 123 |
| lf_pos_tail_endorse_lex | 4186 | 503 |
| lf_neg_first_person_frustration | 97 | 16 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d7e1cf8bfcb1dd16db0673842b04a30ca5a504614a8fe15e7171d8c0437dc657 | 3bbc07411ce8c277daaafb82d3745f8936fd3ad8f30bd4b0d014ab70818e3ded |
| results/lf_votes.csv | 299229d956520f52e182ff7d7eaa06d8b81b1aba7937205e34d447da4d4dd7cf | d522eb95e8302476d101866facd329f350a0d7a8f48ccd2253bec391f3cdbfd9 |
| simple_vote/weak_labels.csv | f48b41da18c745f4cdee3f20378aeb708831ea1ef5ed9458e6418fe85898a03a | 78e7c12c813271fac2b24c6ea08c95d9d7122cf6778816fb2b26b177b6231fba |

</details>
