# YouTube → SenTube 正向迁移

直接使用 [`YouTube v5`](versions/v1/lfs.py) 的 20 条规则。[汇总数据](summary.json) · [逐条规则明细](versions/v1/results/lf_quality.csv)

## 目标测试集

| 聚合方式 | LF 覆盖率 | 输出覆盖率 | 冲突率 | 弱标签全量 | 弱标签已覆盖 | TF-IDF + LR | BERT |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [多数票](versions/v1/simple_vote/metrics.json) | 24.02% | 23.96% | 0.06% | 35.86% / 22.89% | 76.47% / 95.57% | 73.89% / 97.79% | — |
| [Snorkel](versions/v1/Snorkel/metrics.json) | 24.02% | 24.02% | 0.06% | 28.17% / 23.42% | 70.58% / 97.53% | 52.34% / 97.94% | — |

表中成对分数依次为 Macro-F1 和准确率。全量指标把弃权计为漏判，已覆盖指标只看实际输出的样本。LF 覆盖率统计至少一条规则投票的样本，冲突率统计收到不同类别投票的样本。

## 输出数量

测试预测数依次对应 non-spam、spam。弱标签分布不含弃权。

| 聚合方式 | 训练弱标签 / 总数 | 测试弱标签 / 总数 | 弱标签分布 | LR 预测分布 | BERT 预测分布 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 多数票 | 2,641 / 11,317 | 768 / 3,206 | 715 / 53 | 3135 / 71 | — |
| Snorkel | 2,663 / 11,317 | 770 / 3,206 | 761 / 9 | 3204 / 2 | — |

## 聚合与下游训练明细

- [多数票 弱标签评估](versions/v1/simple_vote/report.md) · [逐条弱标签](versions/v1/simple_vote/weak_labels.csv) · [LR 选参和验证结果（C=10）](versions/v1/simple_vote/tfidf_lr_results/report.md) · [测试预测](versions/v1/simple_vote/tfidf_lr_results/test_predictions.csv)
- [Snorkel 弱标签评估](versions/v1/Snorkel/report.md) · [逐条弱标签](versions/v1/Snorkel/weak_labels.csv) · [LR 选参和验证结果（C=1）](versions/v1/Snorkel/tfidf_lr_results/report.md) · [测试预测](versions/v1/Snorkel/tfidf_lr_results/test_predictions.csv)

## 单条 LF 的迁移表现

域偏移失配 4 条，有效迁移 11 条，低频或中等迁移 4 条，休眠未触发 1 条。

| LF | 目标倾向 | 源域验证准确率 | 源域训练覆盖 | 目标训练覆盖 | 目标测试票数 | 目标测试准确率 | 目标训练冲突率 | 迁移状态 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `lf_short_positive_praise_ham` | non-spam | 100.00% | 16.07% | 12.72% | 453 | 99.78% | 0.10% | 有效迁移 |
| `lf_short_appreciation_ham` | non-spam | 100.00% | 15.42% | 10.45% | 371 | 100.00% | 0.00% | 有效迁移 |
| `lf_video_opinion` | non-spam | 100.00% | 8.24% | 2.44% | 70 | 100.00% | 0.19% | 有效迁移 |
| `lf_song_emotion_lexicon_ham` | non-spam | 100.00% | 1.30% | 1.58% | 45 | 97.78% | 0.04% | 有效迁移 |
| `lf_search_directive_promo` | spam | 100.00% | 1.30% | 1.34% | 21 | 28.57% | 0.23% | 域偏移失配 |
| `lf_promotional_link` | spam | 100.00% | 4.03% | 1.03% | 11 | 100.00% | 0.18% | 有效迁移 |
| `lf_personal_reaction` | non-spam | 100.00% | 0.59% | 0.55% | 18 | 94.44% | 0.04% | 有效迁移 |
| `lf_nostalgia_time_reflection_ham` | non-spam | 75.00% | 2.19% | 0.51% | 17 | 100.00% | 0.01% | 有效迁移 |
| `lf_money_offer` | spam | 100.00% | 1.84% | 0.49% | 15 | 13.33% | 0.04% | 域偏移失配 |
| `lf_self_promotion` | spam | 100.00% | 11.21% | 0.16% | 7 | 57.14% | 0.00% | 域偏移失配 |
| `lf_emotional_impact_ham` | non-spam | 100.00% | 0.24% | 0.11% | 1 | 100.00% | 0.00% | 有效迁移 |
| `lf_engagement_cluster_no_opinion` | spam | 100.00% | 4.39% | 0.11% | 4 | 25.00% | 0.02% | 域偏移失配 |
| `lf_negative_song_reaction_ham` | non-spam | 100.00% | 0.53% | 0.10% | 2 | 100.00% | 0.00% | 有效迁移 |
| `lf_reciprocal_engagement_spam` | spam | 100.00% | 6.76% | 0.08% | 3 | 100.00% | 0.00% | 有效迁移 |
| `lf_checkout_share_promo` | spam | 100.00% | 15.78% | 0.05% | 3 | 66.67% | 0.00% | 低频或中等迁移 |
| `lf_view_discussion` | non-spam | 100.00% | 3.50% | 0.04% | 0 | — | 0.01% | 低频或中等迁移 |
| `lf_urgency_social_proof_promo` | spam | 100.00% | 0.42% | 0.04% | 1 | 100.00% | 0.01% | 有效迁移 |
| `lf_checkout_possessive_content` | spam | 100.00% | 14.47% | 0.04% | 3 | 66.67% | 0.00% | 低频或中等迁移 |
| `lf_comment_bait_spam` | spam | 100.00% | 1.60% | 0.01% | 0 | — | 0.00% | 低频或中等迁移 |
| `lf_multilingual_promo_cta` | none | 100.00% | 0.24% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
