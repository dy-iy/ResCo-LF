# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 3200 | 488 |
| LF 覆盖 | 1978 → 4669 | 289 → 710 |
| LF 新增 / 丢失覆盖 | 2691 / 0 | 421 / 0 |
| 聚合输出 | 1978 → 4669 | 289 → 710 |
| 新增 / 丢失输出 | 2691 / 0 | 421 / 0 |
| 预测变化样本 | 2826 | 450 |
| 类别翻转 | 135 | 29 |
| 投票未变但聚合预测变化 | 64 | 15 |
| LF 冲突 | 14 → 64 | 1 → 7 |
| 概率变化样本 | 4666 | 710 |
| 最大概率差的均值 | 0.042227 | 0.045757 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 11.45% | 30.60% |
| 全量 Macro-F1 | 14.96% | 39.69% |

验证集：修复 384 · 退化 1 · 新增误标 66


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_sexist_female_slur_phrase | 404 | 57 |
| lf_new_not_sexist_general_profanity_no_slur | 2003 | 299 |
| lf_new_not_sexist_political_hashtag_discourse | 835 | 133 |
| lf_new_sexist_demeaning_womanhood | 33 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 41cec30e8a98da3ef1b54dd61505cc09923eab19543ae4a1acc631980456e53b | dd608e38ced011038b0b5126b626bc193c91f5a53e4827acdb0afe3c228b9f21 |
| results/lf_votes.csv | 48f5807387b384e4d005ca13debc9f036ddf1e53795d4d7d49d6a1e4426cdaab | 7e99418c99c3046be1467ef300a35d07be3ff3c3300c70e86deabff8833b69af |
| Snorkel/weak_labels.csv | 7ff6471bb2c5c143d77ba46b09c823eaa780eb3a10949d19cd98eb78792d06a8 | 737694d2110c300a066df1ad89f5abdbc91547c4d49ee71a1cc0bf190dc999e7 |

</details>
