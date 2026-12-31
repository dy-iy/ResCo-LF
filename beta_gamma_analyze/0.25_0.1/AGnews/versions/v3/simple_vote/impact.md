# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 8922 | 1201 |
| LF 覆盖 | 35474 → 38920 | 4147 → 4788 |
| LF 新增 / 丢失覆盖 | 4057 / 611 | 696 / 55 |
| 聚合输出 | 34261 → 38039 | 4013 → 4658 |
| 新增 / 丢失输出 | 4606 / 828 | 744 / 99 |
| 预测变化样本 | 5492 | 847 |
| 类别翻转 | 58 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1505 → 1372 | 155 → 167 |
| 概率变化样本 | 5679 | 865 |
| 最大概率差的均值 | 0.040660 | 0.050863 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.78% | 35.23% |
| 全量 Macro-F1 | 44.33% | 50.71% |

验证集：修复 679 · 退化 25 · 新增误标 69


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_corporate_action | 1166 | 121 |
| lf_tech_consumer_digital | 2812 | 439 |
| lf_sports_team_personnel | 980 | 183 |
| lf_business_finance_markets | 3613 | 344 |
| lf_business_retail_consumer | 677 | 171 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1fc544e9c39e2e474b7cce1da74c4f536aadb84575d64f740522b68e790aa181 | 589b000e37612af43dd632ab3bd2d8a8e7f29a8758a67ea1e19e53cc29f8f65e |
| results/lf_votes.csv | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e | e7aa1cd411446e310d237e4047452e88f7067ba02beadbfde305ef7d2c0c8633 |
| simple_vote/weak_labels.csv | 23dcc1ba05afe69e77996cdacaac945ae844964cba05e59b08950ab84643e6f8 | 05addc61f9600813ef091f4d6e5811e205cec635dccdeb76003bc61a52b9bc33 |

</details>
