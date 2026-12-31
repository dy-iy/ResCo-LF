# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 40 | 10 |
| LF 覆盖 | 1022 → 1043 | 90 → 97 |
| LF 新增 / 丢失覆盖 | 21 / 0 | 7 / 0 |
| 聚合输出 | 1018 → 1039 | 90 → 97 |
| 新增 / 丢失输出 | 21 / 0 | 7 / 0 |
| 预测变化样本 | 21 | 7 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 39 → 39 | 3 → 3 |
| 概率变化样本 | 21 | 7 |
| 最大概率差的均值 | 0.000928 | 0.002185 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.37% | 5.81% |
| 全量 Macro-F1 | 42.15% | 49.13% |

验证集：修复 7 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_invite_code_obfuscated_url | 40 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 158ea55f670e4bc2b5b2e6730e4e6d92560203c6dbc7677dac137f699b18fc45 | dfcc7b77011c846890d68377d91e3a94ae3bb6c833d82fe369678329bd9dcbed |
| results/lf_votes.csv | 9f77bd9fb8269094382705e9dbc348fe557bb2d15ba2c3a414abb9e39d1ee67c | c3aa10a0bcd2e874054cf9b97b91bc4ee2dcc78eac8d3aab88395795fdd45e53 |
| simple_vote/weak_labels.csv | 10b7920a3183c3f07a5a8b249b98d11253ac22bbaa7b476e131fbb482fc067fc | bd472ef77ccb3f94f6ad83dfe5b3342da84b2481e37a7d69da470cfdd9b91a76 |

</details>
