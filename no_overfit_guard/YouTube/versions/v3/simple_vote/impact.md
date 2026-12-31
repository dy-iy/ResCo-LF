# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 206 | 26 |
| LF 覆盖 | 898 → 979 | 79 → 91 |
| LF 新增 / 丢失覆盖 | 81 / 0 | 12 / 0 |
| 聚合输出 | 892 → 967 | 78 → 90 |
| 新增 / 丢失输出 | 81 / 6 | 12 / 0 |
| 预测变化样本 | 87 | 12 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 17 | 1 → 1 |
| 概率变化样本 | 90 | 12 |
| 最大概率差的均值 | 0.026394 | 0.050000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 64.17% | 74.17% |
| 全量 Macro-F1 | 77.81% | 84.75% |

验证集：修复 12 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_critical_reflective_ham | 53 | 8 |
| lf_imperative_subscribe | 72 | 3 |
| lf_solo_positive_ham | 25 | 8 |
| lf_link_engagement_bait | 26 | 2 |
| lf_like_request_bait | 45 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8c6cabb00028d9339be3a4bb65e076480339e6b4a9d7d2ca14accb638997b486 | 32ac9546ddc1380368f578f784c522d279b8c1e1fdf00527796b9db7b6189378 |
| results/lf_votes.csv | 70faea0b285414228e26ce345077ddbbfbd9508e077b5d2e1391f18d207a1591 | 00988b7833e84ce13e550ddb13bc75b2694a838a76babfe946f3578f5b228d95 |
| simple_vote/weak_labels.csv | 685d5a0f78f9ea971d38986e9a4dd5ab7f26953fc550d85c9841ec513582e174 | e292529be6b49110ca4b7e467fb4c64836326c0f42f4b46312710d092f96ef77 |

</details>
