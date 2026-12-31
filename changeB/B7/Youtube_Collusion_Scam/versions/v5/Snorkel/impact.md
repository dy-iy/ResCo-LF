# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 595 | 165 |
| LF 覆盖 | 629 → 863 | 219 → 257 |
| LF 新增 / 丢失覆盖 | 234 / 0 | 38 / 0 |
| 聚合输出 | 629 → 863 | 219 → 257 |
| 新增 / 丢失输出 | 234 / 0 | 38 / 0 |
| 预测变化样本 | 237 | 38 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4 → 18 | 2 → 7 |
| 概率变化样本 | 629 | 179 |
| 最大概率差的均值 | 0.093050 | 0.067795 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 70.45% | 81.17% |
| 全量 Macro-F1 | 82.84% | 88.92% |

验证集：修复 33 · 退化 0 · 新增误标 5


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
| Snorkel/metrics.json | e6ab128943756558cd1b2ae224b6005e9efc148d0900f8e56d2e85fb402acd56 | c74285268b223c4878a5b542d5eb5d8f25d93eb335921da89627857f8904b776 |
| results/lf_votes.csv | c8ba2644f52b3144e4550fb59e1d439611bdfcdd571ba3bcebbcc2ca7d9fb7f1 | 737b190366008f227e88536588c77aedcee9ff2a89e9cb97c245248b5a26d236 |
| Snorkel/weak_labels.csv | 75ff24fd5008422cd50514f64ce08077b8353455577e5bece2f9732fd841f427 | 8a5315bf7f2c91c41bdb2c8d64077a154143c4bebf9c70f1ee1a689099a3e17e |

</details>
