# EDOS A → CMSB 正向迁移

直接使用 [`EDOS v10`](versions/v1/lfs.py) 的 33 条规则。[汇总数据](summary.json) · [逐条规则明细](versions/v1/results/lf_quality.csv)

## 目标测试集

| 聚合方式 | LF 覆盖率 | 输出覆盖率 | 冲突率 | 弱标签全量 | 弱标签已覆盖 | TF-IDF + LR | BERT |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [多数票](versions/v1/simple_vote/metrics.json) | 59.12% | 58.73% | 0.58% | 37.45% / 38.96% | 46.95% / 66.34% | 34.71% / 53.17% **仅预测 non-sexist** | — |
| [Snorkel](versions/v1/Snorkel/metrics.json) | 59.12% | 59.12% | 0.58% | 45.47% / 36.85% | 60.85% / 62.34% | 60.73% / 61.04% | — |

表中成对分数依次为 Macro-F1 和准确率。全量指标把弃权计为漏判，已覆盖指标只看实际输出的样本。LF 覆盖率统计至少一条规则投票的样本，冲突率统计收到不同类别投票的样本。

## 输出数量

测试预测数依次对应 non-sexist、sexist。弱标签分布不含弃权。

| 聚合方式 | 训练弱标签 / 总数 | 测试弱标签 / 总数 | 弱标签分布 | LR 预测分布 | BERT 预测分布 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 多数票 | 1,042 / 1,823 | 306 / 521 | 295 / 11 | 521 / 0 | — |
| Snorkel | 1,049 / 1,823 | 308 / 521 | 170 / 138 | 198 / 323 | — |

## 聚合与下游训练明细

- [多数票 弱标签评估](versions/v1/simple_vote/report.md) · [逐条弱标签](versions/v1/simple_vote/weak_labels.csv) · [LR 选参和验证结果（C=10）](versions/v1/simple_vote/tfidf_lr_results/report.md) · [测试预测](versions/v1/simple_vote/tfidf_lr_results/test_predictions.csv)
- [Snorkel 弱标签评估](versions/v1/Snorkel/report.md) · [逐条弱标签](versions/v1/Snorkel/weak_labels.csv) · [LR 选参和验证结果（C=10）](versions/v1/Snorkel/tfidf_lr_results/report.md) · [测试预测](versions/v1/Snorkel/tfidf_lr_results/test_predictions.csv)

## 单条 LF 的迁移表现

有效迁移 10 条，低频或中等迁移 9 条，休眠未触发 5 条，域偏移失配 9 条。

| LF | 目标倾向 | 源域验证准确率 | 源域训练覆盖 | 目标训练覆盖 | 目标测试票数 | 目标测试准确率 | 目标训练冲突率 | 迁移状态 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `lf_not_sexist_no_female_reference` | non-sexist | 95.20% | 18.47% | 30.88% | 169 | 74.56% | 0.00% | 低频或中等迁移 |
| `lf_not_sexist_url_gender_no_insult` | non-sexist | 100.00% | 7.26% | 12.62% | 58 | 79.31% | 0.05% | 低频或中等迁移 |
| `lf_not_sexist_meta_accusation` | non-sexist | 83.33% | 0.29% | 5.27% | 30 | 16.67% | 0.22% | 域偏移失配 |
| `lf_not_sexist_casual_gender_chat` | non-sexist | 82.05% | 4.14% | 4.83% | 25 | 40.00% | 0.16% | 域偏移失配 |
| `lf_not_sexist_casual_advice` | non-sexist | 100.00% | 3.10% | 2.69% | 10 | 40.00% | 0.05% | 域偏移失配 |
| `lf_not_sexist_attraction_banter` | non-sexist | 87.78% | 4.39% | 2.19% | 13 | 53.85% | 0.11% | 域偏移失配 |
| `lf_not_sexist_profanity_no_female_target` | non-sexist | 100.00% | 4.71% | 1.65% | 12 | 58.33% | 0.00% | 域偏移失配 |
| `lf_not_sexist_family_personal_reference` | non-sexist | 90.32% | 1.81% | 1.26% | 12 | 50.00% | 0.00% | 域偏移失配 |
| `lf_sexist_women_negative_generalization` | sexist | 75.00% | 0.60% | 1.04% | 6 | 83.33% | 0.33% | 有效迁移 |
| `lf_not_sexist_neutral_conversation` | non-sexist | 93.75% | 0.68% | 0.71% | 1 | 100.00% | 0.00% | 有效迁移 |
| `lf_not_sexist_gender_symmetric_discussion` | non-sexist | 83.33% | 0.41% | 0.44% | 3 | 66.67% | 0.05% | 低频或中等迁移 |
| `lf_sexist_third_person_female_slur` | sexist | 93.85% | 3.44% | 0.38% | 2 | 50.00% | 0.00% | 域偏移失配 |
| `lf_sexist_women_inferiority_comparison` | sexist | 100.00% | 0.12% | 0.38% | 3 | 100.00% | 0.11% | 有效迁移 |
| `lf_not_sexist_citation_context` | non-sexist | 96.67% | 1.22% | 0.33% | 5 | 40.00% | 0.00% | 域偏移失配 |
| `lf_not_sexist_supportive_lexicon` | non-sexist | 93.33% | 0.86% | 0.27% | 0 | — | 0.00% | 低频或中等迁移 |
| `lf_sexist_women_generalization` | sexist | 100.00% | 0.19% | 0.27% | 2 | 100.00% | 0.05% | 有效迁移 |
| `lf_sexist_universal_women_negative` | sexist | 100.00% | 0.28% | 0.27% | 0 | — | 0.11% | 低频或中等迁移 |
| `lf_sexist_generalization` | sexist | 100.00% | 0.30% | 0.22% | 3 | 100.00% | 0.05% | 有效迁移 |
| `lf_not_sexist_condemnation` | non-sexist | — | 0.02% | 0.22% | 1 | 100.00% | 0.00% | 有效迁移 |
| `lf_not_sexist_gender_question_no_insult` | non-sexist | 85.71% | 0.30% | 0.16% | 1 | 100.00% | 0.05% | 有效迁移 |
| `lf_sexist_violent_target_female` | sexist | 27.27% | 0.86% | 0.11% | 0 | — | 0.05% | 低频或中等迁移 |
| `lf_sexist_absolute_women_negative` | sexist | 83.33% | 0.26% | 0.11% | 3 | 100.00% | 0.00% | 有效迁移 |
| `lf_sexist_dehumanizing_female_animal` | sexist | 66.67% | 0.29% | 0.11% | 0 | — | 0.00% | 低频或中等迁移 |
| `lf_sexist_quantified_female_negative` | sexist | 100.00% | 0.20% | 0.11% | 2 | 100.00% | 0.00% | 有效迁移 |
| `lf_sexist_gender_roles` | sexist | — | 0.02% | 0.05% | 0 | — | 0.05% | 低频或中等迁移 |
| `lf_not_sexist_individual_praise` | non-sexist | 100.00% | 0.04% | 0.05% | 0 | — | 0.00% | 低频或中等迁移 |
| `lf_sexist_derogatory_female_terms` | sexist | 95.83% | 1.26% | 0.05% | 3 | 33.33% | 0.00% | 域偏移失配 |
| `lf_sexist_gendered_identity_insult` | sexist | 100.00% | 0.06% | 0.05% | 1 | 100.00% | 0.00% | 有效迁移 |
| `lf_sexist_exclusion` | none | 100.00% | 0.01% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_not_sexist_equal_rights` | none | — | 0.01% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_sexist_gender_slurs` | none | 100.00% | 0.84% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_sexist_targeted_insult` | none | 100.00% | 0.18% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_sexist_promiscuity_shame` | none | 66.67% | 0.30% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
