# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 882 | 105 |
| LF 覆盖 | 3159 → 3340 | 343 → 374 |
| LF 新增 / 丢失覆盖 | 181 / 0 | 31 / 0 |
| 聚合输出 | 3141 → 3321 | 342 → 373 |
| 新增 / 丢失输出 | 183 / 3 | 31 / 0 |
| 预测变化样本 | 186 | 31 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 33 → 38 | 2 → 2 |
| 概率变化样本 | 189 | 31 |
| 最大概率差的均值 | 0.020313 | 0.031000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 68.00% | 74.20% |
| 全量 Macro-F1 | 85.67% | 89.58% |

验证集：修复 31 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_informal_chat_ham | 501 | 61 |
| lf_premium_rate_spam | 62 | 7 |
| lf_ask_remember_ham | 87 | 13 |
| lf_lucky_url_spam | 64 | 8 |
| lf_apology_hope_ham | 227 | 26 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4a457bf3a97ece72a33faee50d1e29684fc08a5fdd11b60d4e21d74ad1018710 | 8210559321a1c8531f33b1deebc28d9f3e575182a635db9c9903f1a48b353ada |
| results/lf_votes.csv | c43ffa50c14c00cd61f8e3bc2f40af3b79827d5b592a2d0c5c12bc29b319d4fe | 685df0e81e2ddc519bb4f48837840454fcfddcabcb5ce03df402a372b89a022a |
| simple_vote/weak_labels.csv | 8160280c6f6b9f0abbda08063cd87f2e77a325bde0bdefdf1572066573fd10ff | fc85ef97b9dfe4cd1b9ed11006b11b9ee71da0db802f0066340e2063ecc45d20 |

</details>
