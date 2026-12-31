# YCS → Job Scams 正向迁移

直接使用 [`Youtube_Collusion_Scam v7`](versions/v1/lfs.py) 的 27 条规则。[汇总数据](summary.json) · [逐条规则明细](versions/v1/results/lf_quality.csv)

## 目标测试集

| 聚合方式 | LF 覆盖率 | 输出覆盖率 | 冲突率 | 弱标签全量 | 弱标签已覆盖 | TF-IDF + LR | BERT |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [多数票](versions/v1/simple_vote/metrics.json) | 4.41% | 4.41% | 0.00% | 3.52% / 3.50% | 44.25% / 79.37% | 48.93% / 95.80% **仅预测 non-scam** | — |
| [Snorkel](versions/v1/Snorkel/metrics.json) | 4.41% | 4.41% | 0.00% | 4.33% / 4.34% | 49.60% / 98.41% **仅预测 non-scam** | 训练弱标签缺类，跳过 | — |

表中成对分数依次为 Macro-F1 和准确率。全量指标把弃权计为漏判，已覆盖指标只看实际输出的样本。LF 覆盖率统计至少一条规则投票的样本，冲突率统计收到不同类别投票的样本。

## 输出数量

测试预测数依次对应 non-scam、scam。弱标签分布不含弃权。

| 聚合方式 | 训练弱标签 / 总数 | 测试弱标签 / 总数 | 弱标签分布 | LR 预测分布 | BERT 预测分布 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 多数票 | 439 / 11,318 | 63 / 1,430 | 51 / 12 | 1430 / 0 | — |
| Snorkel | 442 / 11,318 | 63 / 1,430 | 63 / 0 | — | — |

## 聚合与下游训练明细

- [多数票 弱标签评估](versions/v1/simple_vote/report.md) · [逐条弱标签](versions/v1/simple_vote/weak_labels.csv) · [LR 选参和验证结果（C=0.1）](versions/v1/simple_vote/tfidf_lr_results/report.md) · [测试预测](versions/v1/simple_vote/tfidf_lr_results/test_predictions.csv)
- [Snorkel 弱标签评估](versions/v1/Snorkel/report.md) · [逐条弱标签](versions/v1/Snorkel/weak_labels.csv) · [非弃权训练弱标签缺少 scam 类，跳过训练。](versions/v1/Snorkel/tfidf_lr_results/report.md)

## 单条 LF 的迁移表现

休眠未触发 22 条，域偏移失配 1 条，有效迁移 3 条，低频或中等迁移 1 条。

| LF | 目标倾向 | 源域验证准确率 | 源域训练覆盖 | 目标训练覆盖 | 目标测试票数 | 目标测试准确率 | 目标训练冲突率 | 迁移状态 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `lf_market_vs_solicitation_net` | non-scam | 97.44% | 16.40% | 2.19% | 38 | 97.37% | 0.03% | 有效迁移 |
| `lf_channel_meta_critique` | non-scam | 100.00% | 1.91% | 0.79% | 10 | 100.00% | 0.00% | 有效迁移 |
| `lf_capital_profit_testimony` | scam | 100.00% | 18.71% | 0.59% | 12 | 0.00% | 0.02% | 域偏移失配 |
| `lf_patience_hold_no_pitch` | non-scam | 90.91% | 4.94% | 0.40% | 5 | 100.00% | 0.00% | 有效迁移 |
| `lf_praised_third_party_trader` | scam | 100.00% | 9.55% | 0.02% | 0 | — | 0.01% | 低频或中等迁移 |
| `lf_multiple_adviser_testimonials` | none | 100.00% | 11.70% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_referral_with_endorsement` | none | 100.00% | 10.83% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_investment_help_with_social_proof` | none | 100.00% | 9.95% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_market_mechanics_discussion` | none | 94.44% | 5.18% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_independent_risk_discussion` | none | — | 0.56% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_investment_decisions_without_pitch` | none | 100.00% | 1.11% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_crypto_market_banter` | none | 97.96% | 9.08% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_scam_alert_guardrail` | none | 100.00% | 6.61% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_creator_critique_thread` | none | 100.00% | 0.32% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_devotion_endorsement_chain` | none | 100.00% | 3.18% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_profit_witness_lexicon` | none | 100.00% | 19.98% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_market_cycle_chatter` | none | 100.00% | 0.24% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_channel_clickbait_dissent` | none | 100.00% | 0.48% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_generic_trading_profit_claims` | none | 100.00% | 3.74% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_pronoun_mentor_chain` | none | 99.00% | 25.48% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_dm_channel_promo_with_testimony` | none | 100.00% | 1.35% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_banter_no_pitch` | none | 94.44% | 7.17% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_multispeaker_qa_no_solicit` | none | 100.00% | 6.69% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_hype_skeptic_net` | none | 100.00% | 1.35% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_referral_pointer_chain` | none | 100.00% | 6.53% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_usage_fee_complaint` | none | 100.00% | 0.40% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_technical_mechanics_debate` | none | 100.00% | 1.19% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
