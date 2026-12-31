# 六组单向迁移 · 冻结规则直接投票

六个方向等权平均，测试集全量 Macro-F1 为 **32.17%**，覆盖率为 **33.74%**，Q 为 **0.1951**。

每条规则一票，忽略弃权票。最高票并列或无票时弃权。全量 Macro-F1 把弃权计为真实类别的漏判，已覆盖准确率只统计给出预测的样本。Q 先在每个真实类别内计算（正确数 − 误标数）/ 样本数，再按类别等权平均。

[实验说明](../README.md) · [下游 TF-IDF + LR](downstream/report.md) · [完整指标](summary.json)

## 目标测试集

| 迁移方向 | 源版本 | Macro-F1 | Q | 覆盖率 | 已覆盖准确率 | 正确 / 误标 / 弃权 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| [YouTube → SenTube](YouTube_to_SenTube/original/simple_vote/metrics.json) | v5 | 35.86% | 0.2482 | 23.96% | 95.57% | 734 / 34 / 2,438 |
| [IMDb → Rotten Tomatoes](IMDb_to_RottenTomatoes/original/simple_vote/metrics.json) | v4 | 5.97% | 0.0263 | 3.56% | 86.84% | 33 / 5 / 1,028 |
| [Yelp → TripAdvisor](Yelp_to_TripAdvisor/original/simple_vote/metrics.json) | v7 | 73.38% | 0.5351 | 84.63% | 93.48% | 2,897 / 202 / 563 |
| [AGNews → HuffPost](AGNews_to_HuffPost/original/simple_vote/metrics.json) | v7 | 36.83% | 0.1975 | 27.15% | 85.66% | 866 / 145 / 2,713 |
| [EDOS A → CMSB](EDOS_to_CMSB/original/simple_vote/metrics.json) | v10 | 37.45% | 0.1580 | 58.73% | 66.34% | 203 / 103 / 215 |
| [YCS → Job Scams](YCS_to_JobScams/original/simple_vote/metrics.json) | v7 | 3.52% | 0.0055 | 4.41% | 79.37% | 50 / 13 / 1,367 |

## 测试集上的逐条规则诊断

每次移除一条规则后重新投票。表中列出移除后 Macro-F1 降幅最大的规则。点击规则名可查看所有规则。诊断结果不参与筛选。

| 迁移方向 | 未触发 / 总规则数 | 移除后降幅最大的规则 | 移除后 Macro-F1 | 降幅（百分点） |
| --- | ---: | --- | ---: | ---: |
| YouTube → SenTube | 3 / 20 | [lf_short_positive_praise_ham](YouTube_to_SenTube/original/simple_vote/lf_quality.csv) | 31.05% | +4.81 |
| IMDb → Rotten Tomatoes | 7 / 19 | [lf_neg_lex_disappointment](IMDb_to_RottenTomatoes/original/simple_vote/lf_quality.csv) | 4.22% | +1.75 |
| Yelp → TripAdvisor | 1 / 33 | [lf_neg_negated_praise](Yelp_to_TripAdvisor/original/simple_vote/lf_quality.csv) | 70.28% | +3.10 |
| AGNews → HuffPost | 2 / 36 | [lf_world_politics](AGNews_to_HuffPost/original/simple_vote/lf_quality.csv) | 31.83% | +5.01 |
| EDOS A → CMSB | 11 / 33 | [lf_not_sexist_no_female_reference](EDOS_to_CMSB/original/simple_vote/lf_quality.csv) | 22.38% | +15.06 |
| YCS → Job Scams | 23 / 27 | [lf_market_vs_solicitation_net](YCS_to_JobScams/original/simple_vote/lf_quality.csv) | 1.08% | +2.44 |

## 训练集覆盖、验证集表现与明细

| 迁移方向 | 训练覆盖率 | 验证 Macro-F1 | 按 split 和 id 关联 |
| --- | ---: | ---: | --- |
| YouTube → SenTube | 23.34% | 36.60% | [弱标签](YouTube_to_SenTube/original/simple_vote/weak_labels.csv) · [投票矩阵](YouTube_to_SenTube/original/simple_vote/lf_votes.csv) · [验证与测试预测](YouTube_to_SenTube/original/simple_vote/predictions.csv) |
| IMDb → Rotten Tomatoes | 3.60% | 5.08% | [弱标签](IMDb_to_RottenTomatoes/original/simple_vote/weak_labels.csv) · [投票矩阵](IMDb_to_RottenTomatoes/original/simple_vote/lf_votes.csv) · [验证与测试预测](IMDb_to_RottenTomatoes/original/simple_vote/predictions.csv) |
| Yelp → TripAdvisor | 84.43% | 73.70% | [弱标签](Yelp_to_TripAdvisor/original/simple_vote/weak_labels.csv) · [投票矩阵](Yelp_to_TripAdvisor/original/simple_vote/lf_votes.csv) · [验证与测试预测](Yelp_to_TripAdvisor/original/simple_vote/predictions.csv) |
| AGNews → HuffPost | 25.86% | 33.45% | [弱标签](AGNews_to_HuffPost/original/simple_vote/weak_labels.csv) · [投票矩阵](AGNews_to_HuffPost/original/simple_vote/lf_votes.csv) · [验证与测试预测](AGNews_to_HuffPost/original/simple_vote/predictions.csv) |
| EDOS A → CMSB | 57.16% | 36.95% | [弱标签](EDOS_to_CMSB/original/simple_vote/weak_labels.csv) · [投票矩阵](EDOS_to_CMSB/original/simple_vote/lf_votes.csv) · [验证与测试预测](EDOS_to_CMSB/original/simple_vote/predictions.csv) |
| YCS → Job Scams | 3.88% | 3.66% | [弱标签](YCS_to_JobScams/original/simple_vote/weak_labels.csv) · [投票矩阵](YCS_to_JobScams/original/simple_vote/lf_votes.csv) · [验证与测试预测](YCS_to_JobScams/original/simple_vote/predictions.csv) |
