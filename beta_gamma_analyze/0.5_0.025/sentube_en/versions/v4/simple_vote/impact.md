# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 502 | 50 |
| LF 覆盖 | 6452 → 6496 | 921 → 923 |
| LF 新增 / 丢失覆盖 | 47 / 3 | 3 / 1 |
| 聚合输出 | 6445 → 6492 | 918 → 923 |
| 新增 / 丢失输出 | 51 / 4 | 6 / 1 |
| 预测变化样本 | 55 | 7 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 44 → 12 | 4 → 1 |
| 概率变化样本 | 90 | 8 |
| 最大概率差的均值 | 0.003135 | 0.002133 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.24% | 57.62% |
| 全量 Macro-F1 | 79.33% | 82.10% |

验证集：修复 6 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_review_feedback | 34 | 2 |
| lf_embedded_gadget_domain | 122 | 8 |
| lf_reasoned_long_commentary | 233 | 25 |
| lf_evaluative_contrast_comment | 165 | 18 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9010f63efe6a9806d5eb4b518ac11c602cf5be148309fd23dd9e9438cde4d83f | 615c523e2f2a8009538a72e523042e8b45b03567de33c98e211cb3bc9c0633c6 |
| results/lf_votes.csv | a85b5ad76e798f00756bdc87ea7e685e096b61e714d5912198db65e32931ecad | 641d19f25f829e0f98ffcb8d23d985e014e16207b9f45e9e92f74be388dbba95 |
| simple_vote/weak_labels.csv | 2c00282f0f615a48b77ec616e5409767f1bffd0fec5ae9c49a21bc7604348698 | d485505a6e3ae847111e8f324e86c7c761a136c7196e4720e8023c7bface1b95 |

</details>
