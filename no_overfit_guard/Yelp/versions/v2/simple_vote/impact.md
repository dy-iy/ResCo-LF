# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 16936 | 2245 |
| LF 覆盖 | 5373 → 17912 | 762 → 2353 |
| LF 新增 / 丢失覆盖 | 12539 / 0 | 1591 / 0 |
| 聚合输出 | 5275 → 17422 | 751 → 2303 |
| 新增 / 丢失输出 | 12280 / 133 | 1563 / 11 |
| 预测变化样本 | 12457 | 1576 |
| 类别翻转 | 44 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 110 → 891 | 11 → 96 |
| 概率变化样本 | 12592 | 1591 |
| 最大概率差的均值 | 0.204127 | 0.206193 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 18.13% | 52.26% |
| 全量 Macro-F1 | 29.59% | 63.00% |

验证集：修复 1300 · 退化 3 · 新增误标 265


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
| simple_vote/metrics.json | 663630b91c56d1e39589f4680ad5b99a080691bdef94b3d99fafd33596c94bee | 1737cfd4fbaac2cddd82a124967ea9f26bce201bb552190a4a297af0e23cba0b |
| results/lf_votes.csv | 34393926447381486ccd10e0d36242871bf362ba592b2a04d00cdb620f90fcb5 | 19d65f0ddec13f4c9a1fd8d6feab09621cbdec57689c486f126a6877ba0e9d02 |
| simple_vote/weak_labels.csv | 91d06406978ed685214059cc55506e9a4f7ca97082e178196f139a587e0eabbd | f1519e7c56d931bef8803c3a6317729f67df9714124511b26f1899cb6fc344d6 |

</details>
