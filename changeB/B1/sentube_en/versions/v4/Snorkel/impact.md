# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 40 | 10 |
| LF 覆盖 | 1022 → 1043 | 90 → 97 |
| LF 新增 / 丢失覆盖 | 21 / 0 | 7 / 0 |
| 聚合输出 | 1022 → 1043 | 90 → 97 |
| 新增 / 丢失输出 | 21 / 0 | 7 / 0 |
| 预测变化样本 | 37 | 10 |
| 类别翻转 | 16 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 39 → 39 | 3 → 3 |
| 概率变化样本 | 347 | 43 |
| 最大概率差的均值 | 0.001333 | 0.002192 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.81% | 4.99% |
| 全量 Macro-F1 | 27.87% | 32.94% |

验证集：修复 3 · 退化 0 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_invite_code_obfuscated_url | 40 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 4c3649893c4ba9c7208eba421b4dc732a8be531ca394592b123c3a13d9bf02a1 | 818a4f4d23deb4b56c05d08fb771738d74860346d7fa3daebdc6955e310e5be5 |
| results/lf_votes.csv | 9f77bd9fb8269094382705e9dbc348fe557bb2d15ba2c3a414abb9e39d1ee67c | c3aa10a0bcd2e874054cf9b97b91bc4ee2dcc78eac8d3aab88395795fdd45e53 |
| Snorkel/weak_labels.csv | 5035697bcd8fa1267e77b92e83c2ded8c0c5bdc8aea699de7e53e3ead2251a6a | f4325698c6f25a1c2e150e0613ecf743bcda3c5321b301ee82840173ae18bb5b |

</details>
