# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1372 | 207 |
| LF 覆盖 | 11124 → 11276 | 1624 → 1654 |
| LF 新增 / 丢失覆盖 | 152 / 0 | 30 / 0 |
| 聚合输出 | 10238 → 10405 | 1490 → 1525 |
| 新增 / 丢失输出 | 239 / 72 | 45 / 10 |
| 预测变化样本 | 319 | 57 |
| 类别翻转 | 8 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1248 → 1331 | 186 → 197 |
| 概率变化样本 | 384 | 66 |
| 最大概率差的均值 | 0.010774 | 0.013241 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 76.28% | 77.81% |
| 全量 Macro-F1 | 78.09% | 81.14% |

验证集：修复 36 · 退化 8 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_strong_intensity_lex | 733 | 111 |
| lf_neg_service_booking_mixup_lex | 421 | 69 |
| lf_neg_facility_shortfall_lex | 335 | 41 |
| lf_neg_tail_net_lex | 714 | 119 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9ae544dd78e6e9ab43a5d05eccfd26f2b542cdb5ac7f300b195b471888cf0719 | a28094fafcd71b41cc8175653438c6851d69d758df088540954c6fb8be7a998b |
| results/lf_votes.csv | b7ee2b78f7407edd833af2e893cdcdf6c1d74a0dccedda4b0c7aafd3ca959771 | 7afc0ee1bbcc1f9fd6a23301eadb1e164922aecdc739e8bcd042ace207b69e7b |
| simple_vote/weak_labels.csv | 58704e66c3648766113433225bb92dc38c6eaa773683e4987ffb1f9543148439 | 85a7dd3c777b9fe7b9db600e4c898129e996f72a39adb0f4f6f242cd0edef669 |

</details>
