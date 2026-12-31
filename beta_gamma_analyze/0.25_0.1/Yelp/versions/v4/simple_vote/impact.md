# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 4684 | 630 |
| LF 覆盖 | 24301 → 24575 | 3105 → 3148 |
| LF 新增 / 丢失覆盖 | 327 / 53 | 51 / 8 |
| 聚合输出 | 22460 → 22840 | 2871 → 2937 |
| 新增 / 丢失输出 | 821 / 441 | 116 / 50 |
| 预测变化样本 | 1355 | 171 |
| 类别翻转 | 93 | 5 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4351 → 4442 | 588 → 589 |
| 概率变化样本 | 2302 | 318 |
| 最大概率差的均值 | 0.023313 | 0.023726 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 66.08% | 68.42% |
| 全量 Macro-F1 | 74.37% | 76.68% |

验证集：修复 107 · 退化 18 · 新增误标 14


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_endweighted_lex | 611 | 80 |
| lf_neg_wont_return | 2001 | 272 |
| lf_neg_wait_narrative | 1567 | 200 |
| lf_neg_closed_business | 640 | 101 |
| lf_neg_contrast_lex | 917 | 121 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 5c5e09be78d33330c8efb482a29a376cdd8db08b66b1071ef61fce01ba0022bd | 152f7171aad69f006d1e0b3c7e7d729b688061aee4fbbf0fb193c00e7734cfc6 |
| results/lf_votes.csv | 33d9cc216f18a121be9ca24c6758cdb8e4d5ba5d2b76a5e4bbd7b8e6669e6117 | 245bf3f5c36e6cc84e9044afcfb67515c3873134ae3754853d9085409b244c3c |
| simple_vote/weak_labels.csv | 02845c0aa7b82d51ca57ebfe5e81907f05e71c094c038eefc4ba7e31f76debc4 | a578f3e6ad9b6d33992567f03b7a0c4b2de992425d59cd6e16f4f8dfef2fdc59 |

</details>
