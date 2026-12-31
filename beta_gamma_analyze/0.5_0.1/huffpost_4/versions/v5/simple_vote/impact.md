# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1586 | 201 |
| LF 覆盖 | 5716 → 6217 | 826 → 893 |
| LF 新增 / 丢失覆盖 | 504 / 3 | 73 / 6 |
| 聚合输出 | 5568 → 5984 | 801 → 863 |
| 新增 / 丢失输出 | 528 / 112 | 75 / 13 |
| 预测变化样本 | 646 | 88 |
| 类别翻转 | 6 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 245 → 361 | 39 → 49 |
| 概率变化样本 | 689 | 97 |
| 最大概率差的均值 | 0.034562 | 0.034765 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 39.56% | 42.62% |
| 全量 Macro-F1 | 54.20% | 58.46% |

验证集：修复 66 · 退化 9 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_events | 16 | 8 |
| lf_world_intl_affairs_lex | 758 | 91 |
| lf_sci_earth_study_lex | 604 | 78 |
| lf_world_rights_detention_lex | 60 | 8 |
| lf_business_consumer_retail_lex | 192 | 21 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d01f363a69f0ff41f8bc0146bcaf45c867f8ae2a746df47801765ba0f380979b | 2971ec3eaa03bf93ea761fe8808af0993ac6900312cad1cbb36a4ffa9d75fc9b |
| results/lf_votes.csv | 8b31fad6f2c7feee179e4e113c18c1e0907916cf478c67952e7676ffb69cf9ef | 0171dc954c314087cbcb72c662e220bcc3886e5e8757e71e0d30dc3f17d65a34 |
| simple_vote/weak_labels.csv | f68b5f329a13c4033d173b12c92ca30e9bfcc5aab556557fd7e2d629d929d0e2 | 6cffd68404975cdcffd616d57240c16c7e37f560c71bad8b0c052bfb41008846 |

</details>
