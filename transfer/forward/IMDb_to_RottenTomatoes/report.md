# IMDb → Rotten Tomatoes 正向迁移

直接使用 [`IMDb v4`](versions/v1/lfs.py) 的 19 条规则。[汇总数据](summary.json) · [逐条规则明细](versions/v1/results/lf_quality.csv)

## 目标测试集

| 聚合方式 | LF 覆盖率 | 输出覆盖率 | 冲突率 | 弱标签全量 | 弱标签已覆盖 | TF-IDF + LR | BERT |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [多数票](versions/v1/simple_vote/metrics.json) | 3.56% | 3.56% | 0.00% | 5.97% / 3.10% | 86.38% / 86.84% | 59.42% / 60.23% | — |
| [Snorkel](versions/v1/Snorkel/metrics.json) | 3.56% | 3.56% | 0.00% | 5.97% / 3.10% | 86.38% / 86.84% | 59.08% / 59.76% | — |

表中成对分数依次为 Macro-F1 和准确率。全量指标把弃权计为漏判，已覆盖指标只看实际输出的样本。LF 覆盖率统计至少一条规则投票的样本，冲突率统计收到不同类别投票的样本。

## 输出数量

测试预测数依次对应 negative、positive。弱标签分布不含弃权。

| 聚合方式 | 训练弱标签 / 总数 | 测试弱标签 / 总数 | 弱标签分布 | LR 预测分布 | BERT 预测分布 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 多数票 | 307 / 8,526 | 38 / 1,066 | 24 / 14 | 683 / 383 | — |
| Snorkel | 308 / 8,526 | 38 / 1,066 | 24 / 14 | 670 / 396 | — |

## 聚合与下游训练明细

- [多数票 弱标签评估](versions/v1/simple_vote/report.md) · [逐条弱标签](versions/v1/simple_vote/weak_labels.csv) · [LR 选参和验证结果（C=10）](versions/v1/simple_vote/tfidf_lr_results/report.md) · [测试预测](versions/v1/simple_vote/tfidf_lr_results/test_predictions.csv)
- [Snorkel 弱标签评估](versions/v1/Snorkel/report.md) · [逐条弱标签](versions/v1/Snorkel/weak_labels.csv) · [LR 选参和验证结果（C=10）](versions/v1/Snorkel/tfidf_lr_results/report.md) · [测试预测](versions/v1/Snorkel/tfidf_lr_results/test_predictions.csv)

## 单条 LF 的迁移表现

有效迁移 11 条，低频或中等迁移 5 条，休眠未触发 3 条。

| LF | 目标倾向 | 源域验证准确率 | 源域训练覆盖 | 目标训练覆盖 | 目标测试票数 | 目标测试准确率 | 目标训练冲突率 | 迁移状态 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `lf_neg_lex_disappointment` | negative | 81.04% | 41.37% | 1.16% | 16 | 75.00% | 0.01% | 低频或中等迁移 |
| `lf_pos_lex_praise` | positive | 89.02% | 20.20% | 0.80% | 5 | 80.00% | 0.01% | 有效迁移 |
| `lf_pos_worth_watching` | positive | 89.07% | 8.37% | 0.76% | 8 | 100.00% | 0.00% | 有效迁移 |
| `lf_pos_verdict_phrase` | positive | 81.72% | 12.62% | 0.63% | 5 | 100.00% | 0.00% | 有效迁移 |
| `lf_neg_regret_counterfactual` | negative | 88.83% | 6.97% | 0.33% | 2 | 100.00% | 0.00% | 有效迁移 |
| `lf_positive_recommendation` | positive | 96.67% | 1.52% | 0.27% | 2 | 100.00% | 0.00% | 有效迁移 |
| `lf_neg_verdict_phrase` | negative | 91.79% | 7.65% | 0.25% | 5 | 100.00% | 0.00% | 有效迁移 |
| `lf_negative_waste` | negative | 94.23% | 3.96% | 0.16% | 3 | 100.00% | 0.00% | 有效迁移 |
| `lf_negative_strong_review` | negative | 100.00% | 2.25% | 0.08% | 2 | 100.00% | 0.00% | 有效迁移 |
| `lf_positive_strong_review` | positive | 82.35% | 1.61% | 0.07% | 1 | 100.00% | 0.00% | 有效迁移 |
| `lf_pos_net_tail` | positive | 79.44% | 28.28% | 0.07% | 0 | — | 0.00% | 低频或中等迁移 |
| `lf_positive_enjoyment` | positive | 86.96% | 0.99% | 0.02% | 0 | — | 0.00% | 低频或中等迁移 |
| `lf_neg_net_tail` | negative | 96.51% | 9.82% | 0.02% | 0 | — | 0.00% | 低频或中等迁移 |
| `lf_negative_recommendation` | negative | 88.24% | 0.88% | 0.01% | 0 | — | 0.00% | 低频或中等迁移 |
| `lf_neg_contrast_conclusion` | negative | 94.24% | 4.67% | 0.01% | 1 | 100.00% | 0.00% | 有效迁移 |
| `lf_neg_lex_contrast_tail` | none | 93.05% | 19.48% | 0.00% | 1 | 100.00% | 0.00% | 有效迁移 |
| `lf_neg_dissent_positive_reviews` | none | 90.91% | 0.62% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_neg_adaptation_comparison` | none | 73.24% | 2.42% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_neg_tail_letdown` | none | 95.45% | 0.66% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
