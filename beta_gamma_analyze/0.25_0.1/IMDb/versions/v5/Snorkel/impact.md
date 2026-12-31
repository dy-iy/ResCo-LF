# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 10584 | 1353 |
| LF 覆盖 | 13028 → 14803 | 1621 → 1866 |
| LF 新增 / 丢失覆盖 | 2014 / 239 | 271 / 26 |
| 聚合输出 | 13028 → 14803 | 1621 → 1866 |
| 新增 / 丢失输出 | 2014 / 239 | 271 / 26 |
| 预测变化样本 | 2570 | 337 |
| 类别翻转 | 317 | 40 |
| 投票未变但聚合预测变化 | 27 | 7 |
| LF 冲突 | 880 → 1600 | 130 → 218 |
| 概率变化样本 | 11841 | 1472 |
| 最大概率差的均值 | 0.067617 | 0.070092 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.80% | 63.68% |
| 全量 Macro-F1 | 67.51% | 72.67% |

验证集：修复 221 · 退化 24 · 新增误标 90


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
| Snorkel/metrics.json | 0bbd4ef50b206b84f154d26c4476a9075c754389cb2e5ba16002fededc17043f | 03ddf531ee8f6af6c90bc10ee361287a454cd991d817c84db3d62b704e59fe01 |
| results/lf_votes.csv | a229f2cc01fc3e7ab7d87a0be1b3a4ce5d6515b1a45d47527c70d384da08741c | 8eff48b1c550b9276a1fb0023e598810690fcdd0391de643d8d7c749e19f5b7d |
| Snorkel/weak_labels.csv | d9c4252f36c7a3667488ef173c3d35c694077919589b2e27f51a531d4360593c | dbda4edf4cd3866bb467e9ab1280ccfb9b8dd02f871b298914b2e219026c5e7f |

</details>
