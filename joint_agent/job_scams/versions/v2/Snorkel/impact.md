# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 7193 | 894 |
| LF 覆盖 | 2044 → 7438 | 273 → 941 |
| LF 新增 / 丢失覆盖 | 5497 / 103 | 677 / 9 |
| 聚合输出 | 2044 → 7438 | 273 → 941 |
| 新增 / 丢失输出 | 5497 / 103 | 677 / 9 |
| 预测变化样本 | 5600 | 686 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 116 | 0 → 23 |
| 概率变化样本 | 7538 | 950 |
| 最大概率差的均值 | 0.022235 | 0.024031 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 18.61% | 63.55% |
| 全量 Macro-F1 | 27.54% | 50.82% |

验证集：修复 649 · 退化 9 · 新增误标 28


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_team_responsibilities | 545 | 68 |
| lf_nonscam_generic_job_cues | 7026 | 866 |
| lf_scam_corporate_boilerplate | 28 | 8 |
| lf_scam_multi_title_generic | 27 | 7 |
| lf_scam_generic_admin_duties | 122 | 27 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 44760ed4928ced799b145cc98f9c361159d6e78f0637f5faf45ec42d465485c7 | 6845aa1baf7a778532d97ffcf5d8ca1d988d8700443473e7d399d83e4501853e |
| results/lf_votes.csv | 5d50fd87babf3f3c6b5046c062cefc92ab92a3baa25d954d093df7766b2f45a9 | 9be3e92436c31b593f0d9b231234bfa5fbf18a7d0af620570135c3cbecc41ef7 |
| Snorkel/weak_labels.csv | 3f82d4c58d294eade978af4bbe7a30e740ce5cb1891460e11a41495d882d35ae | 056ed606eaee307b16d71b7412bf499f1ba6820bf4594602909efebbfdd8908e |

</details>
