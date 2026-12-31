# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 503 | 82 |
| LF 覆盖 | 2244 → 2607 | 353 → 405 |
| LF 新增 / 丢失覆盖 | 386 / 23 | 60 / 8 |
| 聚合输出 | 2244 → 2607 | 353 → 405 |
| 新增 / 丢失输出 | 386 / 23 | 60 / 8 |
| 预测变化样本 | 455 | 73 |
| 类别翻转 | 46 | 5 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 14 → 31 | 4 → 5 |
| 概率变化样本 | 2456 | 379 |
| 最大概率差的均值 | 0.005412 | 0.006107 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.40% | 14.50% |
| 全量 Macro-F1 | 16.72% | 19.16% |

验证集：修复 48 · 退化 6 · 新增误标 17


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 12 | 4 |
| lf_sexist_dehumanize_violence | 17 | 6 |
| lf_sexist_women_overgeneralization | 31 | 6 |
| lf_not_sexist_advice_reassurance | 76 | 12 |
| lf_sexist_ideology_objectification | 372 | 54 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bf91251cf3b43b0901ef4fac0b2f81215356d4acf0f55fa3abb65b8fa8bfeabb | 7d8a966f7d967341f16d53243d35ac4e911683ce54bf4ff9597ab0982bc45625 |
| results/lf_votes.csv | 7b725e363dd7ea1ab75a8fc2dacabc1ea7b5d691d02504aecbbf5a95dc6d564b | 5f57b38e4c3e12cc0a61f8db8e80b40f38729cc8bf76159c47fccc7a966d8992 |
| Snorkel/weak_labels.csv | 930f7d255c06a76d5f35166f3025f5d8c37e829df15f33ab8607dc2da706e90a | 3b8c217aca3bb08f8b9e18e300312ebd8dad1a47dc941a6343dd8f55a718caa8 |

</details>
