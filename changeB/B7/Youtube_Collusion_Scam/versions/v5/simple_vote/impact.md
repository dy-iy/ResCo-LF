# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 595 | 165 |
| LF 覆盖 | 629 → 863 | 219 → 257 |
| LF 新增 / 丢失覆盖 | 234 / 0 | 38 / 0 |
| 聚合输出 | 626 → 853 | 218 → 254 |
| 新增 / 丢失输出 | 234 / 7 | 38 / 2 |
| 预测变化样本 | 241 | 40 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4 → 18 | 2 → 7 |
| 概率变化样本 | 247 | 41 |
| 最大概率差的均值 | 0.097333 | 0.063312 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 70.13% | 79.87% |
| 全量 Macro-F1 | 82.62% | 87.92% |

验证集：修复 32 · 退化 2 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_peer_allocation_banter_zero | 355 | 95 |
| lf_coordinated_dm_testimonial_one | 235 | 72 |
| lf_holding_panic_dca_zero | 144 | 36 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1d1bc14c75ae513f90b4b09da4f1a716e64b54f7285b24418dd3bb47f8c1e33f | 7315b85e723b7189966ad4bb60dd6ab267c620c537a229c794292955302ff78a |
| results/lf_votes.csv | c8ba2644f52b3144e4550fb59e1d439611bdfcdd571ba3bcebbcc2ca7d9fb7f1 | 737b190366008f227e88536588c77aedcee9ff2a89e9cb97c245248b5a26d236 |
| simple_vote/weak_labels.csv | ca6fe6a96b82a1feb3b0f3c3f9a4e873cd5844936aaa6315018f66938d833b03 | d75fd6c11377b93d971e1cdf3b435cd347560d8cb0f356b5dacf7cf1d587ff2e |

</details>
