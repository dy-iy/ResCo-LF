# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 9035 | 1139 |
| LF 覆盖 | 7238 → 9635 | 917 → 1217 |
| LF 新增 / 丢失覆盖 | 2398 / 1 | 302 / 2 |
| 聚合输出 | 7238 → 9635 | 917 → 1217 |
| 新增 / 丢失输出 | 2398 / 1 | 302 / 2 |
| 预测变化样本 | 2407 | 305 |
| 类别翻转 | 8 | 1 |
| 投票未变但聚合预测变化 | 6 | 1 |
| LF 冲突 | 129 → 293 | 16 → 52 |
| 概率变化样本 | 2907 | 386 |
| 最大概率差的均值 | 0.013441 | 0.017999 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 61.73% | 82.02% |
| 全量 Macro-F1 | 49.93% | 56.55% |

验证集：修复 292 · 退化 3 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_scam_pitch_balance | 8 | 4 |
| lf_non_scam_prof_pipeline_balance | 9018 | 1131 |
| lf_scam_home_income_balance | 20 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | ad0ae017f0be2e07dff26c57b68f83170182fba3d707f81c039cffddc54da85d | 65e5d670d47ac40c50444b386d45361bedd60fc78c8fd630390898c7198f557f |
| results/lf_votes.csv | f74e95ab958b44f291ef526519c7a68a5fca146b6c6e0755d4dbde772ba215f3 | f4c2f7c5d8346d85a42b95ccbcf96fc88bf900ab8021252a6ea3633eb11dc82c |
| Snorkel/weak_labels.csv | 0c4b3ae1004b3f224b2e100350d038b329ab48a2d40217baf54b51a5e528cc00 | 51a203a086c541eddaf0f4f1ce39b61e3d7e7889b195c9c0226f3255bff1feef |

</details>
