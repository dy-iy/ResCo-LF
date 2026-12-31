# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 7577 | 1114 |
| LF 覆盖 | 11083 → 10901 | 1621 → 1607 |
| LF 新增 / 丢失覆盖 | 238 / 420 | 33 / 47 |
| 聚合输出 | 11083 → 10901 | 1621 → 1607 |
| 新增 / 丢失输出 | 238 / 420 | 33 / 47 |
| 预测变化样本 | 1033 | 138 |
| 类别翻转 | 375 | 58 |
| 投票未变但聚合预测变化 | 29 | 4 |
| LF 冲突 | 856 → 972 | 130 → 122 |
| 概率变化样本 | 8070 | 1187 |
| 最大概率差的均值 | 0.063570 | 0.065517 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 83.99% | 82.46% |
| 全量 Macro-F1 | 80.86% | 82.61% |

验证集：修复 48 · 退化 76 · 新增误标 43


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance_net | 293 | 54 |
| lf_pos_aspect_praise | 6140 | 903 |
| lf_neg_expectation_failure_lex | 1371 | 194 |
| lf_neg_lexicon_final35_contrast | 527 | 84 |
| lf_neg_booking_confirmation_pattern | 59 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7c6364bc3914d51da14074abb96eac201debd82dec4163602859ab4e59c60a50 | 873cdefeacedcfdabdec5a0fcf7489c876aff3b29e91453c5ef32a6b7495b8c9 |
| results/lf_votes.csv | 675472fa90ae0858e1bcce301c873d20fb99ed40429af12e674066c002100582 | 2c28316f75b21e17940ca24d468b752ed32dd4c6053996a904d82bcd67f9140d |
| Snorkel/weak_labels.csv | 9604586ff0a9b3240b7afd8ebb8deb0ec6bd4d9a36a90fd211918a4c6fcf7933 | 137a5b44bf79683b725b3d17b5015d64193ad499092d6f38ace8abc25391dfde |

</details>
