# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 268 | 32 |
| LF 覆盖 | 3220 → 3243 | 363 → 367 |
| LF 新增 / 丢失覆盖 | 23 / 0 | 4 / 0 |
| 聚合输出 | 3209 → 3230 | 363 → 366 |
| 新增 / 丢失输出 | 25 / 4 | 4 / 1 |
| 预测变化样本 | 29 | 5 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 21 → 27 | 1 → 3 |
| 概率变化样本 | 33 | 6 |
| 最大概率差的均值 | 0.003179 | 0.005667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 72.20% | 72.80% |
| 全量 Macro-F1 | 88.10% | 87.98% |

验证集：修复 4 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_personal_narrative_balance | 268 | 32 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6896f66e8c05fefdd5ba9563249c017fd281ca7948ffcfdb8bbd5f51d713137c | 1b64f7a8cbeedd676767aca4015ea1648d8d65c6f4a534aa9b7aa836c3471937 |
| results/lf_votes.csv | cd3df10ad2b520129e60f48a103d96fd74aefc5eaec126aed94592b84d4c30f3 | a3e5931843eed248adf71a61f9d4c02322a959580344469790a0356875b01cb1 |
| simple_vote/weak_labels.csv | 9d4528cdc77b4560aca4c88be5985471e79493aa613431d68098f4011da4b4e4 | fc637b0ba48bb785334165a5a199de6eb6bf8ba1de62d069ddb3d592fa5f6bc1 |

</details>
