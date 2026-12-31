# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 235 | 37 |
| LF 覆盖 | 568 → 684 | 89 → 112 |
| LF 新增 / 丢失覆盖 | 116 / 0 | 23 / 0 |
| 聚合输出 | 559 → 674 | 89 → 111 |
| 新增 / 丢失输出 | 117 / 2 | 23 / 1 |
| 预测变化样本 | 119 | 24 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 11 → 13 | 0 → 1 |
| 概率变化样本 | 119 | 24 |
| 最大概率差的均值 | 0.032456 | 0.046154 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 31.54% | 37.69% |
| 全量 Macro-F1 | 46.82% | 52.38% |

验证集：修复 17 · 退化 1 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_mkr_girls_banter | 27 | 7 |
| lf_nonsexist_womensday_context | 188 | 24 |
| lf_sexist_disclaimer_negative | 14 | 3 |
| lf_sexist_dislikes_female_role | 7 | 2 |
| lf_sexist_female_appearance_judgement | 0 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | eb7f7afc03ca4c447bdc16dcd793277887c2f32c9c4a79dd044b27b7e8888232 | 34ca82a3452042d2071287e0843725ab34e8cc9094b77b2993e2dd3292b7698e |
| results/lf_votes.csv | 8443fb8be8ba5cc4460f9a50d9a49810029cd272b5b9429b9f882170a48dcaa8 | 3eee81f4197930820f89499bf702753b1bc69dea3856e44a829f4ca97ca9e9ab |
| simple_vote/weak_labels.csv | 7f25c2b01eb532686656012377d058f0684c438655cfff48dcfdde2109375c06 | acaca319e7942b4e2955215691f2bb638982c1517435120f50bb8f8716969f46 |

</details>
