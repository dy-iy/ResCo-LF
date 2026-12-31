# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 241 | 74 |
| LF 覆盖 | 699 → 776 | 225 → 244 |
| LF 新增 / 丢失覆盖 | 89 / 12 | 19 / 0 |
| 聚合输出 | 699 → 776 | 225 → 244 |
| 新增 / 丢失输出 | 89 / 12 | 19 / 0 |
| 预测变化样本 | 101 | 19 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 5 | 2 → 3 |
| 概率变化样本 | 411 | 131 |
| 最大概率差的均值 | 0.034921 | 0.029463 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 72.40% | 77.92% |
| 全量 Macro-F1 | 84.15% | 87.43% |

验证集：修复 17 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_market_mechanics_discussion | 65 | 18 |
| lf_banter_thread_no_promo | 62 | 26 |
| lf_long_chatter_no_pitch | 142 | 47 |
| lf_video_reference_qa_no_promo | 32 | 13 |
| lf_position_chat_without_solicitation | 19 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | eb8afba4de8fac06745232fe22e2e5d0805b8e0d5a47762058e09ef67e3821f5 | 20a0e5bd95fedd82f585abe9afd17d7b6567175def6c88dafe99f8fd7a48f19b |
| results/lf_votes.csv | bbf5fd6f5a439e22caf58fc81c905ba6327156e4d5665c0c4d723b4962e07d8b | 91194b09e1ddc74ca029b12aca7bf5c72356085d12995c05d34e5d2f50779fb1 |
| Snorkel/weak_labels.csv | 0cf388fbaaf9963d0a46427d8bf994a0b6e2c6575a6d371893e072fb17b3d088 | dc09e3f5ad5af5cae65f4740ecee32a5095f6ff501f895005417a7abd63cd6ee |

</details>
