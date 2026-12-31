# Yelp → TripAdvisor 正向迁移

直接使用 [`Yelp v7`](versions/v1/lfs.py) 的 33 条规则。[汇总数据](summary.json) · [逐条规则明细](versions/v1/results/lf_quality.csv)

## 目标测试集

| 聚合方式 | LF 覆盖率 | 输出覆盖率 | 冲突率 | 弱标签全量 | 弱标签已覆盖 | TF-IDF + LR | BERT |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [多数票](versions/v1/simple_vote/metrics.json) | 87.00% | 84.63% | 14.72% | 73.38% / 79.11% | 84.78% / 93.48% | 80.49% / 91.07% | — |
| [Snorkel](versions/v1/Snorkel/metrics.json) | 87.00% | 87.00% | 14.72% | 66.02% / 79.25% | 74.85% / 91.09% | 59.33% / 85.17% | — |

表中成对分数依次为 Macro-F1 和准确率。全量指标把弃权计为漏判，已覆盖指标只看实际输出的样本。LF 覆盖率统计至少一条规则投票的样本，冲突率统计收到不同类别投票的样本。

## 输出数量

测试预测数依次对应 negative、positive。弱标签分布不含弃权。

| 聚合方式 | 训练弱标签 / 总数 | 测试弱标签 / 总数 | 弱标签分布 | LR 预测分布 | BERT 预测分布 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 多数票 | 10,820 / 12,815 | 3,099 / 3,662 | 347 / 2752 | 322 / 3340 | — |
| Snorkel | 11,176 / 12,815 | 3,186 / 3,662 | 185 / 3001 | 100 / 3562 | — |

## 聚合与下游训练明细

- [多数票 弱标签评估](versions/v1/simple_vote/report.md) · [逐条弱标签](versions/v1/simple_vote/weak_labels.csv) · [LR 选参和验证结果（C=10）](versions/v1/simple_vote/tfidf_lr_results/report.md) · [测试预测](versions/v1/simple_vote/tfidf_lr_results/test_predictions.csv)
- [Snorkel 弱标签评估](versions/v1/Snorkel/report.md) · [逐条弱标签](versions/v1/Snorkel/weak_labels.csv) · [LR 选参和验证结果（C=10）](versions/v1/Snorkel/tfidf_lr_results/report.md) · [测试预测](versions/v1/Snorkel/tfidf_lr_results/test_predictions.csv)

## 单条 LF 的迁移表现

有效迁移 22 条，低频或中等迁移 6 条，域偏移失配 5 条。

| LF | 目标倾向 | 源域验证准确率 | 源域训练覆盖 | 目标训练覆盖 | 目标测试票数 | 目标测试准确率 | 目标训练冲突率 | 迁移状态 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `lf_pos_experience_praise` | positive | 84.74% | 21.56% | 66.70% | 2381 | 94.92% | 13.34% | 有效迁移 |
| `lf_pos_lexicon_weighted` | positive | 90.58% | 17.89% | 45.48% | 1662 | 98.07% | 6.99% | 有效迁移 |
| `lf_pos_tail_praise_lexicon` | positive | 87.04% | 13.59% | 42.77% | 1555 | 95.69% | 9.86% | 有效迁移 |
| `lf_pos_tail_net_praise` | positive | 84.34% | 17.31% | 40.06% | 1411 | 96.17% | 8.46% | 有效迁移 |
| `lf_pos_short_food_praise` | positive | 88.18% | 15.63% | 22.34% | 827 | 97.70% | 2.22% | 有效迁移 |
| `lf_neg_negated_praise` | negative | 79.63% | 13.22% | 16.82% | 598 | 28.93% | 13.12% | 域偏移失配 |
| `lf_pos_enthusiasm_lexicon` | positive | 90.83% | 7.84% | 15.50% | 558 | 99.64% | 3.32% | 有效迁移 |
| `lf_pos_value_satisfaction` | positive | 79.78% | 4.88% | 10.22% | 385 | 95.58% | 2.40% | 有效迁移 |
| `lf_pos_endorsement_pattern` | positive | 88.64% | 10.62% | 9.87% | 378 | 96.56% | 1.99% | 有效迁移 |
| `lf_positive_service` | positive | 83.03% | 3.89% | 8.50% | 306 | 95.75% | 1.86% | 有效迁移 |
| `lf_positive_return` | positive | 92.81% | 4.86% | 5.06% | 193 | 99.48% | 0.99% | 有效迁移 |
| `lf_neg_mixed_net_negative` | negative | 98.63% | 8.64% | 3.41% | 132 | 93.18% | 0.31% | 有效迁移 |
| `lf_positive_product` | positive | 84.57% | 3.66% | 2.76% | 93 | 93.55% | 0.65% | 有效迁移 |
| `lf_neg_lexicon_weighted` | negative | 98.22% | 6.44% | 2.13% | 83 | 95.18% | 0.16% | 有效迁移 |
| `lf_neg_lukewarm_disappoint` | negative | 92.54% | 4.72% | 2.05% | 85 | 67.06% | 1.13% | 低频或中等迁移 |
| `lf_neg_price_value_complaint` | negative | 82.91% | 5.59% | 1.74% | 63 | 39.68% | 1.07% | 域偏移失配 |
| `lf_neg_lukewarm_lexicon` | negative | 92.00% | 3.03% | 1.70% | 72 | 54.17% | 1.01% | 域偏移失配 |
| `lf_neg_dismissal_pattern` | negative | 94.25% | 9.15% | 1.60% | 55 | 65.45% | 0.79% | 低频或中等迁移 |
| `lf_negative_service` | negative | 98.81% | 2.92% | 1.26% | 39 | 71.79% | 0.39% | 低频或中等迁移 |
| `lf_neg_service_friction` | negative | 100.00% | 2.07% | 0.77% | 31 | 90.32% | 0.21% | 有效迁移 |
| `lf_neg_wait_service_lexicon` | negative | 89.47% | 3.21% | 0.76% | 24 | 62.50% | 0.38% | 低频或中等迁移 |
| `lf_neg_hype_disappointment` | negative | 85.66% | 6.48% | 0.55% | 19 | 52.63% | 0.31% | 域偏移失配 |
| `lf_neg_conclusion_lexicon` | negative | 96.23% | 1.34% | 0.51% | 15 | 80.00% | 0.14% | 有效迁移 |
| `lf_neg_service_friction_narrative` | negative | 92.16% | 1.30% | 0.48% | 13 | 76.92% | 0.16% | 低频或中等迁移 |
| `lf_pos_superlative_short` | positive | 93.12% | 3.87% | 0.44% | 9 | 100.00% | 0.04% | 有效迁移 |
| `lf_pos_exceeded_hype` | positive | 92.86% | 4.02% | 0.42% | 23 | 95.65% | 0.05% | 有效迁移 |
| `lf_negative_return` | negative | 98.09% | 3.94% | 0.26% | 10 | 80.00% | 0.06% | 有效迁移 |
| `lf_neg_phone_billing_dispute` | negative | 94.44% | 0.88% | 0.20% | 5 | 100.00% | 0.02% | 有效迁移 |
| `lf_pos_return_intent` | positive | 95.36% | 3.72% | 0.15% | 2 | 100.00% | 0.02% | 有效迁移 |
| `lf_neg_redirect_pattern` | negative | 95.10% | 6.55% | 0.08% | 6 | 33.33% | 0.04% | 域偏移失配 |
| `lf_negative_quality` | negative | 100.00% | 0.26% | 0.03% | 2 | 100.00% | 0.03% | 有效迁移 |
| `lf_neg_no_return_intent` | negative | 98.26% | 3.98% | 0.02% | 1 | 100.00% | 0.01% | 有效迁移 |
| `lf_neg_final_verdict_lexicon` | negative | 100.00% | 2.87% | 0.01% | 0 | — | 0.00% | 低频或中等迁移 |
