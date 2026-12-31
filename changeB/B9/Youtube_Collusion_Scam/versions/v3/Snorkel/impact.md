# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 468 | 152 |
| LF 覆盖 | 556 → 669 | 183 → 212 |
| LF 新增 / 丢失覆盖 | 125 / 12 | 30 / 1 |
| 聚合输出 | 556 → 669 | 183 → 212 |
| 新增 / 丢失输出 | 125 / 12 | 30 / 1 |
| 预测变化样本 | 144 | 33 |
| 类别翻转 | 7 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 34 | 1 → 12 |
| 概率变化样本 | 479 | 145 |
| 最大概率差的均值 | 0.052666 | 0.055177 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.12% | 68.18% |
| 全量 Macro-F1 | 73.46% | 81.19% |

验证集：修复 32 · 退化 1 · 新增误标 0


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
| Snorkel/metrics.json | 977153b795459ccc998b578eeae8a3bdab6e53e2805726076ba0fa41e849243e | 54a2ed6be4849a0108c3998ab4fcb0773ca862f90ddbd568b776fce6b71d7dc6 |
| results/lf_votes.csv | 970f663db5e08c24233a92e95187f8dbf4726e9db30cc5d14070edb531537a7a | 45f71eac0eebc7b5ddfd930159ab1eabacf767e54e08a81e8a5dbedbf25aa033 |
| Snorkel/weak_labels.csv | 65dd7eba0e8ef0216977e3e221dfc7f0323e801c677a200f3aff31d4af8fa994 | 8b928c4d3924a1ff79eb9bdddff055c0bedee0c9078ce1fd1deb656c49a3b3ea |

</details>
