# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 16936 | 2245 |
| LF 覆盖 | 5373 → 17912 | 762 → 2353 |
| LF 新增 / 丢失覆盖 | 12539 / 0 | 1591 / 0 |
| 聚合输出 | 5373 → 17912 | 762 → 2353 |
| 新增 / 丢失输出 | 12539 / 0 | 1591 / 0 |
| 预测变化样本 | 12744 | 1604 |
| 类别翻转 | 205 | 13 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 110 → 891 | 11 → 96 |
| 概率变化样本 | 17912 | 2353 |
| 最大概率差的均值 | 0.248479 | 0.255965 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 18.16% | 52.16% |
| 全量 Macro-F1 | 29.55% | 62.18% |

验证集：修复 1300 · 退化 8 · 新增误标 304


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_lex_pos_overall | 10128 | 1341 |
| lf_lex_neg_overall | 3614 | 470 |
| lf_lex_neg_service_wait | 1768 | 235 |
| lf_final_verdict_negative | 1928 | 227 |
| lf_lex_pos_staff_clean | 9077 | 1269 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | fcffa1b419d04729ac3eb29ae6013c25d12bd2664ef07f486b2e4d0ea271b79d | 075866ec23577dd1f34fda97ae16e4155dc7d8d2096b4e7a86054793bb35f717 |
| results/lf_votes.csv | 34393926447381486ccd10e0d36242871bf362ba592b2a04d00cdb620f90fcb5 | 19d65f0ddec13f4c9a1fd8d6feab09621cbdec57689c486f126a6877ba0e9d02 |
| Snorkel/weak_labels.csv | 22130cbb532df34085eb70cc6ba25ca8a885d584bcd4d0f1ee9cb694a29f75bd | 5771d81eb52e8b1341bc41969f927f25328b0ea48b0a3f20ff64cd3f929587e4 |

</details>
