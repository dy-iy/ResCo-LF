# no_overfit_guard 四轮双向迁移

已通过校验的方向为 14/14。各方向等权。覆盖率为聚合后给出标签的测试样本比例，F1 为全量 Macro-F1，弃权计入真实类别的漏判。单类预测计入结果，缺类无法训练的方向只从 LR 均值中剔除。

每项仅用源验证集的前四次决策选定脚本，原样迁移。多数票直接应用，Snorkel 使用目标验证集类别先验，在目标训练投票上拟合。TF-IDF + LR 在非弃权目标训练样本上拟合，并用目标验证集从 0.1、1、10 中选 C。测试标签仅用于评价和诊断。

[机器可读结果](summary.json)

## simple_vote

| 方向与源版本 | 源域弱标 F1 | 目标覆盖率 | 目标弱标 F1 | 已覆盖准确率 | 目标 LR F1 | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS → YouTube](forward/SMS_to_YouTube/report.md) v5 | 88.05% | 44.80% | 27.24% | 47.32% | 47.25% | — |
| [YouTube → SMS](reverse/YouTube_to_SMS/report.md) v5 | 88.91% | 49.40% | 69.60% | 98.79% | 95.04% | — |
| [YouTube → SenTube](forward/YouTube_to_SenTube/report.md) v5 | 88.91% | 48.19% | 45.51% | 93.46% | 74.10% | — |
| [SenTube → YouTube](reverse/SenTube_to_YouTube/report.md) v5 | 62.86% | 43.20% | 48.16% | 82.41% | 73.19% | — |
| [IMDb → RottenTomatoes](forward/IMDb_to_RottenTomatoes/report.md) v5 | 66.84% | 3.47% | 6.34% | 94.59% | 47.28% | — |
| [RottenTomatoes → IMDb](reverse/RottenTomatoes_to_IMDb/report.md) v5 | 47.80% | 86.76% | 76.18% | 82.16% | 83.57% | — |
| [Yelp → TripAdvisor](forward/Yelp_to_TripAdvisor/report.md) v5 | 80.82% | 89.16% | 80.81% | 93.69% | 87.58% | — |
| [TripAdvisor → Yelp](reverse/TripAdvisor_to_Yelp/report.md) v5 | 80.78% | 52.13% | 61.94% | 90.36% | 88.22% | — |
| [AGNews → HuffPost](forward/AGNews_to_HuffPost/report.md) v5 | 69.67% | 39.58% | 46.20% | 82.90% | 70.96% | — |
| [HuffPost → AGNews](reverse/HuffPost_to_AGNews/report.md) v5 | 58.12% | 52.85% | 59.15% | 86.23% | 80.58% | — |
| [EDOS → CMSB](forward/EDOS_to_CMSB/report.md) v5 | 21.66% | 21.69% | 24.25% | 77.88% | 34.71% | LR 仅预测 non-sexist |
| [CMSB → EDOS](reverse/CMSB_to_EDOS/report.md) v5 | 42.57% | 10.45% | 8.27% | 42.58% | 56.87% | — |
| [YCS → JobScams](forward/YCS_to_JobScams/report.md) v5 | 83.79% | 1.19% | 1.15% | 94.12% | 48.93% | 弱标签 仅预测 non-scam。LR 仅预测 non-scam |
| [JobScams → YCS](reverse/JobScams_to_YCS/report.md) v5 | 48.31% | 17.21% | 13.68% | 48.18% | 30.77% | LR 仅预测 collusion scam |
| **正向均值** | 71.39% | 35.44% | 33.07% | 83.42% | 58.69% | 弱标 7 组，已覆盖 7 组，LR 7 组 |
| **反向均值** | 61.34% | 44.57% | 48.14% | 75.82% | 72.61% | 弱标 7 组，已覆盖 7 组，LR 7 组 |
| **全部均值** | 66.36% | 40.01% | 40.61% | 79.62% | 65.65% | 弱标 14 组，已覆盖 14 组，LR 14 组 |

## Snorkel

| 方向与源版本 | 源域弱标 F1 | 目标覆盖率 | 目标弱标 F1 | 已覆盖准确率 | 目标 LR F1 | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS → YouTube](forward/SMS_to_YouTube/report.md) v5 | 88.21% | 47.20% | 30.19% | 49.15% | 46.48% | — |
| [YouTube → SMS](reverse/YouTube_to_SMS/report.md) v5 | 88.28% | 49.40% | 40.78% | 85.43% | 56.22% | — |
| [YouTube → SenTube](forward/YouTube_to_SenTube/report.md) v5 | 88.28% | 48.75% | 39.10% | 95.91% | 57.50% | — |
| [SenTube → YouTube](reverse/SenTube_to_YouTube/report.md) v5 | 52.60% | 43.60% | 47.35% | 80.73% | 74.70% | — |
| [IMDb → RottenTomatoes](forward/IMDb_to_RottenTomatoes/report.md) v5 | 67.23% | 3.47% | 6.34% | 94.59% | 47.28% | — |
| [RottenTomatoes → IMDb](reverse/RottenTomatoes_to_IMDb/report.md) v5 | 48.96% | 93.60% | 78.43% | 81.11% | 86.15% | — |
| [Yelp → TripAdvisor](forward/Yelp_to_TripAdvisor/report.md) v5 | 81.11% | 91.86% | 78.82% | 92.15% | 80.40% | — |
| [TripAdvisor → Yelp](reverse/TripAdvisor_to_Yelp/report.md) v5 | 80.73% | 53.39% | 61.69% | 88.66% | 87.05% | — |
| [AGNews → HuffPost](forward/AGNews_to_HuffPost/report.md) v5 | 69.17% | 41.03% | 47.04% | 82.46% | 70.33% | — |
| [HuffPost → AGNews](reverse/HuffPost_to_AGNews/report.md) v5 | 57.90% | 54.77% | 58.66% | 83.65% | 79.71% | — |
| [EDOS → CMSB](forward/EDOS_to_CMSB/report.md) v5 | 16.25% | 21.88% | 24.19% | 77.19% | 35.08% | — |
| [CMSB → EDOS](reverse/CMSB_to_EDOS/report.md) v5 | 39.25% | 11.10% | 5.73% | 43.02% | 43.32% | — |
| [YCS → JobScams](forward/YCS_to_JobScams/report.md) v5 | 84.89% | 1.19% | 1.15% | 94.12% | — | 弱标签 仅预测 non-scam。非弃权训练弱标签缺少 scam 类，跳过训练。 |
| [JobScams → YCS](reverse/JobScams_to_YCS/report.md) v5 | 44.45% | 17.37% | 13.68% | 47.75% | 30.77% | LR 仅预测 collusion scam |
| **正向均值** | 70.73% | 36.48% | 32.41% | 83.65% | 56.18% | 弱标 7 组，已覆盖 7 组，LR 6 组 |
| **反向均值** | 58.88% | 46.18% | 43.76% | 72.91% | 65.42% | 弱标 7 组，已覆盖 7 组，LR 7 组 |
| **全部均值** | 64.81% | 41.33% | 38.08% | 78.28% | 61.15% | 弱标 14 组，已覆盖 14 组，LR 13 组 |
