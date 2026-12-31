# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 10584 | 1353 |
| LF 覆盖 | 13028 → 14803 | 1621 → 1866 |
| LF 新增 / 丢失覆盖 | 2014 / 239 | 271 / 26 |
| 聚合输出 | 12651 → 14223 | 1567 → 1771 |
| 新增 / 丢失输出 | 2171 / 599 | 292 / 88 |
| 预测变化样本 | 2882 | 385 |
| 类别翻转 | 112 | 5 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 880 → 1600 | 130 → 218 |
| 概率变化样本 | 3609 | 473 |
| 最大概率差的均值 | 0.078230 | 0.081191 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 54.60% | 61.68% |
| 全量 Macro-F1 | 66.77% | 71.90% |

验证集：修复 221 · 退化 44 · 新增误标 76


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_net_tail | 730 | 101 |
| lf_pos_tail_lexicon_balance | 968 | 109 |
| lf_pos_emotional_payoff_balance | 7049 | 855 |
| lf_neg_script_logic_defects | 2368 | 319 |
| lf_neg_expectation_disappointment | 1301 | 197 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 36f3f7bf21d1d7d7b120697f1c2e1f83218b35a1960bc5e0530a8efb725ec8d5 | 39123a1527424e7c14518be06e4f9e7cedbbae05b57362bf29bc2c72fbcc7ffc |
| results/lf_votes.csv | a229f2cc01fc3e7ab7d87a0be1b3a4ce5d6515b1a45d47527c70d384da08741c | 8eff48b1c550b9276a1fb0023e598810690fcdd0391de643d8d7c749e19f5b7d |
| simple_vote/weak_labels.csv | 2906b06c28c2d362076995025cb4d780735cfafe587b604600ec05457bfad8f3 | 93c976f6fce981576276554f6d22377793acfb3ecda3ccb3fcf6ef86fd49df09 |

</details>
