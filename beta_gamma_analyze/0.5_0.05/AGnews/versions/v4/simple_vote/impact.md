# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 19674 | 2254 |
| LF 覆盖 | 42254 → 49969 | 5180 → 6139 |
| LF 新增 / 丢失覆盖 | 8360 / 645 | 1007 / 48 |
| 聚合输出 | 40631 → 48235 | 4991 → 5943 |
| 新增 / 丢失输出 | 9059 / 1455 | 1082 / 130 |
| 预测变化样本 | 10628 | 1222 |
| 类别翻转 | 114 | 10 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2242 → 2975 | 246 → 317 |
| 概率变化样本 | 11309 | 1291 |
| 最大概率差的均值 | 0.079009 | 0.072694 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.28% | 45.20% |
| 全量 Macro-F1 | 52.63% | 60.41% |

验证集：修复 1015 · 退化 64 · 新增误标 77


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_corporate_action | 1703 | 158 |
| lf_sports_stats_pattern | 2497 | 501 |
| lf_biz_finance_lexicon | 9974 | 967 |
| lf_tech_web_services | 3865 | 414 |
| lf_biz_market_commodity | 5121 | 517 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | fdf08e9be352667e51667d3b13719bbef3ec1735bcfac612f3bd59efc24f21d9 | 85973471896fedfd6c09c22f9238d7d5f98997dd1ba93f4223413b405584b86e |
| results/lf_votes.csv | ee73fdf57b031b2b60d3fb51d16222fb98e90c1fbbffe92a904bf86196bc5d89 | fb2b4148e38dab4557e8bd4130e78a5722e1097dfb10d247ede43fb506696521 |
| simple_vote/weak_labels.csv | c18059b6cdf9aa305d2a70b5fa5d3d319c14bc088f8e2ac353115c7cf5955549 | 669593d7828f03d3960dfdcd55f3660feff3f554078ca82e9ec3366675cb0a6b |

</details>
