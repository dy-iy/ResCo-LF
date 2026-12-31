# no_set_level_selection 四轮双向迁移

已通过校验的方向为 14/14。各方向等权。覆盖率为聚合后给出标签的测试样本比例，F1 为全量 Macro-F1，弃权计入真实类别的漏判。单类预测计入结果，缺类无法训练的方向只从 LR 均值中剔除。

每项仅用源验证集的前四次决策选定脚本，原样迁移。多数票直接应用，Snorkel 使用目标验证集类别先验，在目标训练投票上拟合。TF-IDF + LR 在非弃权目标训练样本上拟合，并用目标验证集从 0.1、1、10 中选 C。测试标签仅用于评价和诊断。

[机器可读结果](summary.json)

## simple_vote

| 方向与源版本 | 源域弱标 F1 | 目标覆盖率 | 目标弱标 F1 | 已覆盖准确率 | 目标 LR F1 | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS → YouTube](forward/SMS_to_YouTube/report.md) v5 | 89.97% | 48.40% | 28.26% | 53.72% | 42.48% | — |
| [YouTube → SMS](reverse/YouTube_to_SMS/report.md) v5 | 71.68% | 11.80% | 20.46% | 94.92% | 68.50% | — |
| [YouTube → SenTube](forward/YouTube_to_SenTube/report.md) v5 | 71.68% | 26.01% | 33.65% | 95.56% | 74.09% | — |
| [SenTube → YouTube](reverse/SenTube_to_YouTube/report.md) v5 | 64.55% | 25.60% | 27.50% | 68.75% | 47.25% | — |
| [IMDb → RottenTomatoes](forward/IMDb_to_RottenTomatoes/report.md) v5 | 63.63% | 1.97% | 3.86% | 100.00% | 41.73% | — |
| [RottenTomatoes → IMDb](reverse/RottenTomatoes_to_IMDb/report.md) v5 | 45.00% | 88.60% | 73.08% | 78.83% | 75.93% | — |
| [Yelp → TripAdvisor](forward/Yelp_to_TripAdvisor/report.md) v5 | 68.25% | 75.70% | 66.59% | 95.45% | 72.42% | — |
| [TripAdvisor → Yelp](reverse/TripAdvisor_to_Yelp/report.md) v5 | 82.03% | 42.50% | 55.59% | 93.13% | 86.34% | — |
| [AGNews → HuffPost](forward/AGNews_to_HuffPost/report.md) v5 | 58.19% | 23.09% | 32.61% | 85.58% | 66.97% | — |
| [HuffPost → AGNews](reverse/HuffPost_to_AGNews/report.md) v5 | 54.33% | 38.43% | 48.89% | 88.51% | 81.07% | — |
| [EDOS → CMSB](forward/EDOS_to_CMSB/report.md) v5 | 35.30% | 37.04% | 28.89% | 65.80% | 34.71% | LR 仅预测 non-sexist |
| [CMSB → EDOS](reverse/CMSB_to_EDOS/report.md) v5 | 49.56% | 5.55% | 8.84% | 58.56% | 37.22% | — |
| [YCS → JobScams](forward/YCS_to_JobScams/report.md) v5 | 72.19% | 3.08% | 4.33% | 90.91% | 48.93% | LR 仅预测 non-scam |
| [JobScams → YCS](reverse/JobScams_to_YCS/report.md) v5 | 49.17% | 5.48% | 4.11% | 37.14% | 39.48% | — |
| **正向均值** | 65.60% | 30.76% | 28.31% | 83.86% | 54.47% | 弱标 7 组，已覆盖 7 组，LR 7 组 |
| **反向均值** | 59.48% | 31.14% | 34.07% | 74.26% | 62.26% | 弱标 7 组，已覆盖 7 组，LR 7 组 |
| **全部均值** | 62.54% | 30.95% | 31.19% | 79.06% | 58.36% | 弱标 14 组，已覆盖 14 组，LR 14 组 |

## Snorkel

| 方向与源版本 | 源域弱标 F1 | 目标覆盖率 | 目标弱标 F1 | 已覆盖准确率 | 目标 LR F1 | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS → YouTube](forward/SMS_to_YouTube/report.md) v5 | 89.97% | 51.20% | 28.46% | 51.56% | 42.48% | — |
| [YouTube → SMS](reverse/YouTube_to_SMS/report.md) v5 | 71.00% | 11.80% | 9.96% | 83.05% | 46.41% | 弱标签 仅预测 ham。LR 仅预测 ham |
| [YouTube → SenTube](forward/YouTube_to_SenTube/report.md) v5 | 71.00% | 26.14% | 25.67% | 96.78% | 49.46% | LR 仅预测 non-spam |
| [SenTube → YouTube](reverse/SenTube_to_YouTube/report.md) v5 | 49.52% | 26.40% | 28.79% | 69.70% | 47.25% | — |
| [IMDb → RottenTomatoes](forward/IMDb_to_RottenTomatoes/report.md) v5 | 63.24% | 1.97% | 3.86% | 100.00% | 42.02% | — |
| [RottenTomatoes → IMDb](reverse/RottenTomatoes_to_IMDb/report.md) v5 | 44.81% | 94.44% | 75.28% | 78.06% | 77.19% | — |
| [Yelp → TripAdvisor](forward/Yelp_to_TripAdvisor/report.md) v5 | 69.10% | 76.79% | 65.44% | 94.99% | 67.69% | — |
| [TripAdvisor → Yelp](reverse/TripAdvisor_to_Yelp/report.md) v5 | 82.48% | 43.03% | 55.63% | 92.42% | 86.01% | — |
| [AGNews → HuffPost](forward/AGNews_to_HuffPost/report.md) v5 | 58.58% | 23.63% | 32.92% | 84.89% | 67.37% | — |
| [HuffPost → AGNews](reverse/HuffPost_to_AGNews/report.md) v5 | 54.91% | 39.00% | 48.90% | 87.61% | 80.62% | — |
| [EDOS → CMSB](forward/EDOS_to_CMSB/report.md) v5 | 35.13% | 37.04% | 31.03% | 65.80% | 36.58% | — |
| [CMSB → EDOS](reverse/CMSB_to_EDOS/report.md) v5 | 43.01% | 5.73% | 4.01% | 55.02% | 43.10% | LR 仅预测 not sexist |
| [YCS → JobScams](forward/YCS_to_JobScams/report.md) v5 | 72.79% | 3.08% | 2.97% | 95.45% | — | 弱标签 仅预测 non-scam。非弃权训练弱标签缺少 scam 类，跳过训练。 |
| [JobScams → YCS](reverse/JobScams_to_YCS/report.md) v5 | 44.79% | 5.79% | 3.36% | 29.73% | 36.10% | — |
| **正向均值** | 65.69% | 31.41% | 27.19% | 84.21% | 50.93% | 弱标 7 组，已覆盖 7 组，LR 6 组 |
| **反向均值** | 55.79% | 32.31% | 32.28% | 70.80% | 59.53% | 弱标 7 组，已覆盖 7 组，LR 7 组 |
| **全部均值** | 60.74% | 31.86% | 29.73% | 77.50% | 55.56% | 弱标 14 组，已覆盖 14 组，LR 13 组 |
