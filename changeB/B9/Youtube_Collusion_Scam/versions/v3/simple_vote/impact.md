# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 468 | 152 |
| LF 覆盖 | 556 → 669 | 183 → 212 |
| LF 新增 / 丢失覆盖 | 125 / 12 | 30 / 1 |
| 聚合输出 | 554 → 656 | 183 → 207 |
| 新增 / 丢失输出 | 119 / 17 | 26 / 2 |
| 预测变化样本 | 141 | 30 |
| 类别翻转 | 5 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 34 | 1 → 12 |
| 概率变化样本 | 162 | 38 |
| 最大概率差的均值 | 0.061871 | 0.058442 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.12% | 66.56% |
| 全量 Macro-F1 | 73.46% | 80.08% |

验证集：修复 28 · 退化 2 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_market_banter | 49 | 15 |
| lf_guru_praise_net | 280 | 84 |
| lf_private_invite_money_pitch | 79 | 18 |
| lf_market_opinion_net | 139 | 57 |
| lf_channel_banter_nonpromo | 31 | 18 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0227bfb5a5eb0d0c6c4042f3804933194e1a15ac928735630fd1e0c37488d49c | 6408f2984e4af4a6b485716b86975e9f2c232285ebcb409d222d800c8446a1d3 |
| results/lf_votes.csv | 970f663db5e08c24233a92e95187f8dbf4726e9db30cc5d14070edb531537a7a | 45f71eac0eebc7b5ddfd930159ab1eabacf767e54e08a81e8a5dbedbf25aa033 |
| simple_vote/weak_labels.csv | 508a9a1132efbec5bd06d4b5be3012699c9d954ae60b37604590a4396eb86cac | 68e6a50b3270cfd2bac722f2b361b29bf2986881060ca6de029b5411ad054197 |

</details>
