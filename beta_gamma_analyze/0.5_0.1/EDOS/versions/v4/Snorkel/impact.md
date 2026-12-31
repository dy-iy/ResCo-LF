# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 311 | 49 |
| LF 覆盖 | 2189 → 2377 | 332 → 353 |
| LF 新增 / 丢失覆盖 | 218 / 30 | 31 / 10 |
| 聚合输出 | 2189 → 2377 | 332 → 353 |
| 新增 / 丢失输出 | 218 / 30 | 31 / 10 |
| 预测变化样本 | 265 | 42 |
| 类别翻转 | 17 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 20 → 25 | 3 → 5 |
| 概率变化样本 | 1993 | 300 |
| 最大概率差的均值 | 0.004050 | 0.004537 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 11.95% | 12.55% |
| 全量 Macro-F1 | 15.80% | 16.32% |

验证集：修复 19 · 退化 7 · 新增误标 13


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_gender_roles | 3 | 0 |
| lf_not_sexist_url_gender_no_insult | 66 | 14 |
| lf_sexist_class_generalization | 70 | 13 |
| lf_not_sexist_question_clarify | 175 | 22 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 5d53fb492e2084fa6f61467e13e7d2e3e1ffcfd61746605606579d9ed6c6a7f7 | 42ec07343f6211517a8b7d8e179c1702b17754cdf0bc1775a3b166d451b6bc03 |
| results/lf_votes.csv | 9c5a9e0b708484e1e7e57ba3805a8cd27b2f201b4335c956fc817242174c4d8b | a3bef430265a73180def0220993f9a2ad59882365fba3799a35b7726a0b47c96 |
| Snorkel/weak_labels.csv | f7851de26b4cb7fd0b480667c12af211d036a96fcf072c4ce4e9e374598d6694 | 3a396558ba1f17855fc5fd70accf2fcdd0e40247214927dcb8c40af0c038d877 |

</details>
