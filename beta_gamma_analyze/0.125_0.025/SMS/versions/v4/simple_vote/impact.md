# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 997 | 119 |
| LF 覆盖 | 2627 → 2934 | 303 → 339 |
| LF 新增 / 丢失覆盖 | 307 / 0 | 36 / 0 |
| 聚合输出 | 2616 → 2921 | 302 → 338 |
| 新增 / 丢失输出 | 307 / 2 | 36 / 0 |
| 预测变化样本 | 309 | 36 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 27 → 30 | 3 → 3 |
| 概率变化样本 | 310 | 36 |
| 最大概率差的均值 | 0.033873 | 0.036000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.40% | 67.60% |
| 全量 Macro-F1 | 83.76% | 87.97% |

验证集：修复 36 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_promo_link_winner_spam | 63 | 8 |
| lf_first_person_state_ham | 373 | 45 |
| lf_html_entity_chat_ham | 189 | 23 |
| lf_wish_calendar_ham | 214 | 28 |
| lf_personal_plan_ham | 342 | 40 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 407e93a175ca001dde142a6d749268ba6c592eb9ec90edefa4dcaa9180e72c9a | e0a247ff74a07dfdb95237b68cb213058b441d3c66567a1028050a39c6673082 |
| results/lf_votes.csv | 59bf4ae22128bb892fe8d8d849608256d2faa558665d6e71155d8990410cfb49 | 68b014720c1b7ce3cf6799d51924278c1ba17471fe97ced761e02fb4d5166059 |
| simple_vote/weak_labels.csv | 26360a0e11eb92cee077b7a0b162d4c5baa2c53c93e94e33825478a32b32c8fa | 64f32e1e87cb77cc33d68b34c25112507a3595a17a0481c684f1574ccfe293ed |

</details>
