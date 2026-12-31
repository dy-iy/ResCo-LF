# AGNews → HuffPost 正向迁移

直接使用 [`AGnews v7`](versions/v1/lfs.py) 的 36 条规则。[汇总数据](summary.json) · [逐条规则明细](versions/v1/results/lf_quality.csv)

## 目标测试集

| 聚合方式 | LF 覆盖率 | 输出覆盖率 | 冲突率 | 弱标签全量 | 弱标签已覆盖 | TF-IDF + LR | BERT |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [多数票](versions/v1/simple_vote/metrics.json) | 27.77% | 27.15% | 0.81% | 36.83% / 23.25% | 84.96% / 85.66% | 73.71% / 73.98% | — |
| [Snorkel](versions/v1/Snorkel/metrics.json) | 27.77% | 27.77% | 0.81% | 37.12% / 23.58% | 84.24% / 84.91% | 73.08% / 73.42% | — |

表中成对分数依次为 Macro-F1 和准确率。全量指标把弃权计为漏判，已覆盖指标只看实际输出的样本。LF 覆盖率统计至少一条规则投票的样本，冲突率统计收到不同类别投票的样本。

## 输出数量

测试预测数依次对应 World、Sports、Business、Sci/Tech。弱标签分布不含弃权。

| 聚合方式 | 训练弱标签 / 总数 | 测试弱标签 / 总数 | 弱标签分布 | LR 预测分布 | BERT 预测分布 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 多数票 | 3,372 / 13,037 | 1,011 / 3,724 | 193 / 334 / 232 / 252 | 507 / 1167 / 1040 / 1010 | — |
| Snorkel | 3,466 / 13,037 | 1,034 / 3,724 | 193 / 341 / 245 / 255 | 483 / 1174 / 1087 / 980 | — |

## 聚合与下游训练明细

- [多数票 弱标签评估](versions/v1/simple_vote/report.md) · [逐条弱标签](versions/v1/simple_vote/weak_labels.csv) · [LR 选参和验证结果（C=10）](versions/v1/simple_vote/tfidf_lr_results/report.md) · [测试预测](versions/v1/simple_vote/tfidf_lr_results/test_predictions.csv)
- [Snorkel 弱标签评估](versions/v1/Snorkel/report.md) · [逐条弱标签](versions/v1/Snorkel/weak_labels.csv) · [LR 选参和验证结果（C=10）](versions/v1/Snorkel/tfidf_lr_results/report.md) · [测试预测](versions/v1/Snorkel/tfidf_lr_results/test_predictions.csv)

## 单条 LF 的迁移表现

低频或中等迁移 10 条，有效迁移 24 条，休眠未触发 1 条，域偏移失配 1 条。

| LF | 目标倾向 | 源域验证准确率 | 源域训练覆盖 | 目标训练覆盖 | 目标测试票数 | 目标测试准确率 | 目标训练冲突率 | 迁移状态 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `lf_sports_competition` | Sports | 97.13% | 4.36% | 4.24% | 163 | 86.50% | 0.23% | 有效迁移 |
| `lf_world_politics` | World | 84.18% | 7.88% | 3.77% | 148 | 72.97% | 0.35% | 低频或中等迁移 |
| `lf_sports_results` | Sports | 97.10% | 3.25% | 3.47% | 107 | 93.46% | 0.18% | 有效迁移 |
| `lf_technology_science` | Sci/Tech | 79.13% | 2.23% | 2.82% | 126 | 93.65% | 0.04% | 有效迁移 |
| `lf_sports_team_play` | Sports | 96.87% | 4.80% | 2.47% | 87 | 93.10% | 0.11% | 有效迁移 |
| `lf_business_corporate_legal` | Business | 80.53% | 6.46% | 1.82% | 75 | 86.67% | 0.16% | 有效迁移 |
| `lf_technology_computing` | Sci/Tech | 80.54% | 8.24% | 1.81% | 70 | 62.86% | 0.22% | 低频或中等迁移 |
| `lf_business_corporate_action` | Business | 78.94% | 7.34% | 1.61% | 60 | 76.67% | 0.20% | 低频或中等迁移 |
| `lf_sports_match_context` | Sports | 97.74% | 5.29% | 1.58% | 61 | 93.44% | 0.03% | 有效迁移 |
| `lf_tech_web_portal_services` | Sci/Tech | 73.20% | 5.73% | 1.37% | 38 | 68.42% | 0.15% | 低频或中等迁移 |
| `lf_business_macro_labor` | Business | 84.78% | 0.87% | 0.93% | 34 | 85.29% | 0.05% | 有效迁移 |
| `lf_business_economy` | Business | 89.55% | 2.29% | 0.91% | 30 | 86.67% | 0.06% | 有效迁移 |
| `lf_sports_league_context` | Sports | 99.55% | 1.59% | 0.78% | 34 | 100.00% | 0.01% | 有效迁移 |
| `lf_business_earnings` | Business | 89.42% | 1.87% | 0.68% | 31 | 90.32% | 0.03% | 有效迁移 |
| `lf_world_disaster_casualty` | World | 92.49% | 1.22% | 0.58% | 18 | 94.44% | 0.03% | 有效迁移 |
| `lf_business_financial_metrics` | Business | 83.03% | 3.35% | 0.55% | 17 | 76.47% | 0.08% | 低频或中等迁移 |
| `lf_technology_digital_media` | Sci/Tech | 92.73% | 4.31% | 0.54% | 29 | 79.31% | 0.05% | 低频或中等迁移 |
| `lf_business_labor_consumer_macro` | Business | 90.38% | 1.02% | 0.54% | 21 | 95.24% | 0.05% | 有效迁移 |
| `lf_world_mideast_nuclear` | World | 99.17% | 2.50% | 0.53% | 24 | 100.00% | 0.00% | 有效迁移 |
| `lf_business_deal_distress` | Business | 85.36% | 2.31% | 0.50% | 26 | 80.77% | 0.05% | 有效迁移 |
| `lf_world_conflict` | World | 100.00% | 2.53% | 0.48% | 15 | 100.00% | 0.02% | 有效迁移 |
| `lf_tech_security_malware` | Sci/Tech | 98.01% | 1.08% | 0.44% | 12 | 66.67% | 0.05% | 低频或中等迁移 |
| `lf_world_lethal_conflict_report` | World | 98.87% | 2.15% | 0.44% | 13 | 92.31% | 0.02% | 有效迁移 |
| `lf_tech_gaming_console` | Sci/Tech | 89.16% | 0.72% | 0.37% | 13 | 61.54% | 0.06% | 低频或中等迁移 |
| `lf_sports_roster_moves` | Sports | 97.83% | 0.95% | 0.29% | 14 | 100.00% | 0.02% | 有效迁移 |
| `lf_business_retail_consumer` | Business | 84.54% | 0.98% | 0.25% | 14 | 85.71% | 0.04% | 有效迁移 |
| `lf_business_company_results` | Business | 84.38% | 2.13% | 0.25% | 6 | 100.00% | 0.04% | 有效迁移 |
| `lf_business_fx_commodities` | Business | 89.97% | 3.01% | 0.17% | 5 | 80.00% | 0.02% | 有效迁移 |
| `lf_business_energy_oil` | Business | 95.71% | 2.52% | 0.15% | 6 | 100.00% | 0.00% | 有效迁移 |
| `lf_business_trade_policy` | Business | 74.29% | 0.30% | 0.07% | 4 | 25.00% | 0.01% | 域偏移失配 |
| `lf_business_pharma_health` | Business | 92.98% | 0.35% | 0.06% | 5 | 80.00% | 0.00% | 有效迁移 |
| `lf_tech_consumer_gadgets` | Sci/Tech | 92.19% | 0.48% | 0.05% | 4 | 75.00% | 0.01% | 低频或中等迁移 |
| `lf_world_diplomatic_junta` | World | 100.00% | 0.16% | 0.04% | 2 | 100.00% | 0.00% | 有效迁移 |
| `lf_business_equities_market` | Business | 92.31% | 0.14% | 0.03% | 2 | 100.00% | 0.00% | 有效迁移 |
| `lf_sports_scoreline_recap` | Sports | 100.00% | 0.24% | 0.01% | 0 | — | 0.00% | 低频或中等迁移 |
| `lf_sports_cricket_terms` | none | 91.85% | 0.47% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
