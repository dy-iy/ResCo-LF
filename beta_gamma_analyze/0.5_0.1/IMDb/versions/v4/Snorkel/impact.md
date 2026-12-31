# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 8346 | 1053 |
| LF 覆盖 | 13377 → 14643 | 1657 → 1830 |
| LF 新增 / 丢失覆盖 | 1300 / 34 | 176 / 3 |
| 聚合输出 | 13377 → 14643 | 1657 → 1830 |
| 新增 / 丢失输出 | 1300 / 34 | 176 / 3 |
| 预测变化样本 | 1708 | 215 |
| 类别翻转 | 374 | 36 |
| 投票未变但聚合预测变化 | 70 | 5 |
| LF 冲突 | 951 → 1249 | 137 → 167 |
| 概率变化样本 | 9389 | 1196 |
| 最大概率差的均值 | 0.058638 | 0.058554 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.44% | 62.92% |
| 全量 Macro-F1 | 69.08% | 72.66% |

验证集：修复 158 · 退化 21 · 新增误标 54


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
| Snorkel/metrics.json | b359572a12c631e513f8ed38366eec764bf145f477201c5020a2a1eef5db3e5e | a365bc04fcb9430c61a4cc3d4937949261abcb46f65177d389db9721f11fc622 |
| results/lf_votes.csv | 299229d956520f52e182ff7d7eaa06d8b81b1aba7937205e34d447da4d4dd7cf | d522eb95e8302476d101866facd329f350a0d7a8f48ccd2253bec391f3cdbfd9 |
| Snorkel/weak_labels.csv | 3874c03a9220f6b59c7f2768507abba6b44a99e9d43fb481e00aa99e0004ae3b | 5d05e6ecb5e4f25c50695bad374169882c588422b25bcb00bc7663f0fc325a83 |

</details>
