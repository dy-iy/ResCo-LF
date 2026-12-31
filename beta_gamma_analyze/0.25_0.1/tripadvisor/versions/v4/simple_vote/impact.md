# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1710 | 236 |
| LF 覆盖 | 10952 → 11123 | 1594 → 1626 |
| LF 新增 / 丢失覆盖 | 250 / 79 | 39 / 7 |
| 聚合输出 | 10521 → 10572 | 1528 → 1552 |
| 新增 / 丢失输出 | 419 / 368 | 58 / 34 |
| 预测变化样本 | 804 | 93 |
| 类别翻转 | 17 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 613 → 909 | 102 → 130 |
| 概率变化样本 | 930 | 119 |
| 最大概率差的均值 | 0.030330 | 0.025882 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 79.40% | 79.84% |
| 全量 Macro-F1 | 79.67% | 80.62% |

验证集：修复 38 · 退化 30 · 新增误标 21


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 297 | 41 |
| lf_neg_lex_noise_sleep_net | 1165 | 157 |
| lf_neg_reservation_admin | 55 | 10 |
| lf_neg_verdict_tail | 212 | 28 |
| lf_neg_lex_staff_incompetent_net | 193 | 25 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 053cdb66fc4787dcb801745da89ad218fe7198dcc8be89ba527bd9db578b4cf8 | bbc3d08242ea717bd3aaad314144aab0c8e8ff5541036edf59725ee605c3bd3f |
| results/lf_votes.csv | 00ab663daa4b30527697c32b3d0ac4830c59a76ffa841bc8502572ff5fa973ec | 742727a9b0c62c2e79a42ecbd167754a65dd2b0dc2494e3bcc6765b89ec2c221 |
| simple_vote/weak_labels.csv | ed16599a74f3c00539c70065f74e134881e9843f37d7652c033ce44aa10b1125 | 11e81ff02749d4336224802bee662f5caddb5befb85e30aa1a634ff11bb3e80a |

</details>
