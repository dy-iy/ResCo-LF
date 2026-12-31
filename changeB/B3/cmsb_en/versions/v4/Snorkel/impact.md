# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 52 | 16 |
| LF 覆盖 | 557 → 586 | 73 → 81 |
| LF 新增 / 丢失覆盖 | 32 / 3 | 11 / 3 |
| 聚合输出 | 557 → 586 | 73 → 81 |
| 新增 / 丢失输出 | 32 / 3 | 11 / 3 |
| 预测变化样本 | 35 | 14 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 8 | 0 → 0 |
| 概率变化样本 | 588 | 84 |
| 最大概率差的均值 | 0.015633 | 0.030029 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 20.77% | 24.23% |
| 全量 Macro-F1 | 31.99% | 36.90% |

验证集：修复 9 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_link_women_topic | 3 | 3 |
| lf_new_sexist_female_general_negative | 47 | 8 |
| lf_new_sexist_notsexist_feminist | 6 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | fef32d8c9b047820ce4b10e902c0ad9d6a4f701249df70345d500b40c077c4b9 | 65561b2c8eaba2acf697c0b938c528ba03f5964b37f3215c856f7f73e96a5d03 |
| results/lf_votes.csv | 34de072e3e86ae948566c3bfc0c5aa0dbe529445f5e878bf18abaef3a059515e | 25f671b9c7e843739a84b01fe87e3855a4dfa404e3f589ee197cd095340605e7 |
| Snorkel/weak_labels.csv | 0cdf80eaac27d378b37602b9620ef722c17e0b8d694e6ea02f9c319b88078e13 | 6b1fd3628ee44176c4785e95010ebf2180d89be15a292729e9266461fe415021 |

</details>
