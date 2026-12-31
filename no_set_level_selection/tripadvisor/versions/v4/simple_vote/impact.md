# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 7577 | 1114 |
| LF 覆盖 | 11083 → 10901 | 1621 → 1607 |
| LF 新增 / 丢失覆盖 | 238 / 420 | 33 / 47 |
| 聚合输出 | 10689 → 10326 | 1568 → 1527 |
| 新增 / 丢失输出 | 420 / 783 | 62 / 103 |
| 预测变化样本 | 1332 | 183 |
| 类别翻转 | 129 | 18 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 856 → 972 | 130 → 122 |
| 概率变化样本 | 1596 | 218 |
| 最大概率差的均值 | 0.053175 | 0.049179 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 82.02% | 78.74% |
| 全量 Macro-F1 | 80.89% | 81.51% |

验证集：修复 42 · 退化 102 · 新增误标 38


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
| simple_vote/metrics.json | 393ce78a8d4780dc71ba6adf87f1ab59b6699fd391fba9c770bc9e81affc1dc3 | 93910b0bac9aaaa789095e0b1f0aebfa91765dfd044cf95c91126a0b6044741d |
| results/lf_votes.csv | 675472fa90ae0858e1bcce301c873d20fb99ed40429af12e674066c002100582 | 2c28316f75b21e17940ca24d468b752ed32dd4c6053996a904d82bcd67f9140d |
| simple_vote/weak_labels.csv | b284c2e190db47f2c514aeb095ba9e169c63f273e3576bdc451108074a817fe7 | dfc41b8a696a7f8ad679dce2a52685b24c8f2f15daa736a0b3865cddf7e9ffee |

</details>
