# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 323 | 49 |
| LF 覆盖 | 586 → 741 | 81 → 108 |
| LF 新增 / 丢失覆盖 | 155 / 0 | 27 / 0 |
| 聚合输出 | 586 → 741 | 81 → 108 |
| 新增 / 丢失输出 | 155 / 0 | 27 / 0 |
| 预测变化样本 | 173 | 29 |
| 类别翻转 | 18 | 2 |
| 投票未变但聚合预测变化 | 7 | 0 |
| LF 冲突 | 8 → 16 | 0 → 2 |
| 概率变化样本 | 740 | 108 |
| 最大概率差的均值 | 0.098167 | 0.098723 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.23% | 33.08% |
| 全量 Macro-F1 | 36.90% | 46.69% |

验证集：修复 24 · 退化 1 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_sexist_women_capability_restriction | 68 | 14 |
| lf_new_nonsexist_casual_gender_commentary | 247 | 31 |
| lf_new_sexist_men_role_restriction | 8 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 65561b2c8eaba2acf697c0b938c528ba03f5964b37f3215c856f7f73e96a5d03 | 44c2de7cdcbb67428c717d8e54da235801644bb943f3aa570bdbe8bf691173e0 |
| results/lf_votes.csv | 25f671b9c7e843739a84b01fe87e3855a4dfa404e3f589ee197cd095340605e7 | 19edded4d3f9c707b340519ae43dcc0dfab2a562a1b497aec0bb1092a93edea7 |
| Snorkel/weak_labels.csv | 6b1fd3628ee44176c4785e95010ebf2180d89be15a292729e9266461fe415021 | e9132e7b229f263e4958eda3dce1e3fb5adf70e1531b5e62b3d5f8280a3430dc |

</details>
