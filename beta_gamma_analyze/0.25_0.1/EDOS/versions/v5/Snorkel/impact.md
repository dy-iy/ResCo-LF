# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1039 | 170 |
| LF 覆盖 | 2607 → 3008 | 405 → 468 |
| LF 新增 / 丢失覆盖 | 678 / 277 | 108 / 45 |
| 聚合输出 | 2607 → 3008 | 405 → 468 |
| 新增 / 丢失输出 | 678 / 277 | 108 / 45 |
| 预测变化样本 | 981 | 157 |
| 类别翻转 | 26 | 4 |
| 投票未变但聚合预测变化 | 6 | 2 |
| LF 冲突 | 31 → 29 | 5 → 6 |
| 概率变化样本 | 3285 | 513 |
| 最大概率差的均值 | 0.012725 | 0.014253 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 14.50% | 18.00% |
| 全量 Macro-F1 | 19.16% | 22.99% |

验证集：修复 101 · 退化 31 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 26 | 7 |
| lf_sexist_ideology_objectification | 294 | 44 |
| lf_rs_not_sexist_profanity_nogender | 662 | 103 |
| lf_rs_sexist_female_morality_policing | 31 | 8 |
| lf_rs_sexist_women_group_generalization | 40 | 11 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7d8a966f7d967341f16d53243d35ac4e911683ce54bf4ff9597ab0982bc45625 | caf2ff1e5f4d947be011b76dc16ffb0d7a80e2a92d9f51e974ea5eeba9a001c3 |
| results/lf_votes.csv | 5f57b38e4c3e12cc0a61f8db8e80b40f38729cc8bf76159c47fccc7a966d8992 | 0720ac2b2986bd97a0c0c1d9d3e978d345d4e18a5de11a869f61de522a194446 |
| Snorkel/weak_labels.csv | 3b8c217aca3bb08f8b9e18e300312ebd8dad1a47dc941a6343dd8f55a718caa8 | 29fc7039bec467c80c48a3976421275dcb8737d134364c2659f7e676a961addd |

</details>
