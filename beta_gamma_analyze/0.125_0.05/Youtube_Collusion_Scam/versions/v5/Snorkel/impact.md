# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 58 | 15 |
| LF 覆盖 | 776 → 786 | 244 → 249 |
| LF 新增 / 丢失覆盖 | 10 / 0 | 5 / 0 |
| 聚合输出 | 776 → 786 | 244 → 249 |
| 新增 / 丢失输出 | 10 / 0 | 5 / 0 |
| 预测变化样本 | 10 | 5 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 5 | 3 → 3 |
| 概率变化样本 | 391 | 124 |
| 最大概率差的均值 | 0.003560 | 0.007728 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 77.92% | 79.55% |
| 全量 Macro-F1 | 87.43% | 88.43% |

验证集：修复 5 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_second_person_argument_no_pitch | 21 | 7 |
| lf_recovery_testimony_contact_chain | 37 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 20a0e5bd95fedd82f585abe9afd17d7b6567175def6c88dafe99f8fd7a48f19b | 66044b78f7451f74aceedd51eb37d0f2ddfebf288e80e39893f70e473ab38f63 |
| results/lf_votes.csv | 91194b09e1ddc74ca029b12aca7bf5c72356085d12995c05d34e5d2f50779fb1 | 17b811ed1c5d4d385e7cf9448a74e713981cb33800f2fd26018059e06a5919e8 |
| Snorkel/weak_labels.csv | dc09e3f5ad5af5cae65f4740ecee32a5095f6ff501f895005417a7abd63cd6ee | 74cf63c2e93ea0e47a684d734c50fe777e603dd1ade35c90727c6211a2e74686 |

</details>
