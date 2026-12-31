# no_residual 四轮双向迁移

已通过校验的方向为 14/14。各方向等权。覆盖率为聚合后给出标签的测试样本比例，F1 为全量 Macro-F1，弃权计入真实类别的漏判。单类预测计入结果，缺类无法训练的方向只从 LR 均值中剔除。

每项仅用源验证集的前四次决策选定脚本，原样迁移。多数票直接应用，Snorkel 使用目标验证集类别先验，在目标训练投票上拟合。TF-IDF + LR 在非弃权目标训练样本上拟合，并用目标验证集从 0.1、1、10 中选 C。测试标签仅用于评价和诊断。

[机器可读结果](summary.json)

## simple_vote

| 方向与源版本 | 源域弱标 F1 | 目标覆盖率 | 目标弱标 F1 | 已覆盖准确率 | 目标 LR F1 | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS → YouTube](forward/SMS_to_YouTube/report.md) v4 | 88.21% | 46.40% | 16.13% | 34.48% | 34.55% | 弱标签 仅预测 ham。LR 仅预测 ham |
| [YouTube → SMS](reverse/YouTube_to_SMS/report.md) v5 | 82.00% | 11.80% | 24.49% | 88.14% | 87.13% | — |
| [YouTube → SenTube](forward/YouTube_to_SenTube/report.md) v5 | 82.00% | 22.86% | 37.16% | 90.59% | 71.16% | — |
| [SenTube → YouTube](reverse/SenTube_to_YouTube/report.md) v5 | 77.50% | 44.80% | 38.15% | 72.32% | 43.30% | — |
| [IMDb → RottenTomatoes](forward/IMDb_to_RottenTomatoes/report.md) v5 | 58.03% | 3.28% | 5.92% | 94.29% | 35.18% | — |
| [RottenTomatoes → IMDb](reverse/RottenTomatoes_to_IMDb/report.md) v5 | 44.96% | 82.20% | 70.01% | 78.64% | 78.80% | — |
| [Yelp → TripAdvisor](forward/Yelp_to_TripAdvisor/report.md) v5 | 70.71% | 88.23% | 72.68% | 93.75% | 71.56% | — |
| [TripAdvisor → Yelp](reverse/TripAdvisor_to_Yelp/report.md) v4 | 81.90% | 43.97% | 55.54% | 91.20% | 89.91% | — |
| [AGNews → HuffPost](forward/AGNews_to_HuffPost/report.md) v5 | 64.72% | 37.35% | 45.06% | 82.96% | 74.09% | — |
| [HuffPost → AGNews](reverse/HuffPost_to_AGNews/report.md) v5 | 53.20% | 47.00% | 55.66% | 88.33% | 81.54% | — |
| [EDOS → CMSB](forward/EDOS_to_CMSB/report.md) v4 | 29.33% | 13.05% | 10.84% | 47.06% | 42.51% | — |
| [CMSB → EDOS](reverse/CMSB_to_EDOS/report.md) v5 | 61.36% | 63.78% | 51.14% | 78.68% | 61.34% | — |
| [YCS → JobScams](forward/YCS_to_JobScams/report.md) v5 | 86.65% | 0.70% | 0.65% | 90.00% | — | 弱标签 仅预测 non-scam。非弃权训练弱标签缺少 scam 类，跳过训练。 |
| [JobScams → YCS](reverse/JobScams_to_YCS/report.md) v5 | 25.01% | 0.31% | 0.35% | 50.00% | 30.77% | LR 仅预测 collusion scam |
| **正向均值** | 68.52% | 30.27% | 26.92% | 76.16% | 54.84% | 弱标 7 组，已覆盖 7 组，LR 6 组 |
| **反向均值** | 60.85% | 41.98% | 42.19% | 78.19% | 67.54% | 弱标 7 组，已覆盖 7 组，LR 7 组 |
| **全部均值** | 64.68% | 36.12% | 34.56% | 77.17% | 61.68% | 弱标 14 组，已覆盖 14 组，LR 13 组 |

## Snorkel

| 方向与源版本 | 源域弱标 F1 | 目标覆盖率 | 目标弱标 F1 | 已覆盖准确率 | 目标 LR F1 | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS → YouTube](forward/SMS_to_YouTube/report.md) v4 | 88.22% | 46.40% | 21.41% | 38.79% | 38.20% | — |
| [YouTube → SMS](reverse/YouTube_to_SMS/report.md) v5 | 81.00% | 11.80% | 11.47% | 74.58% | 46.41% | LR 仅预测 ham |
| [YouTube → SenTube](forward/YouTube_to_SenTube/report.md) v5 | 81.00% | 23.33% | 29.21% | 95.59% | 55.05% | — |
| [SenTube → YouTube](reverse/SenTube_to_YouTube/report.md) v5 | 57.28% | 44.80% | 39.00% | 73.21% | 44.91% | — |
| [IMDb → RottenTomatoes](forward/IMDb_to_RottenTomatoes/report.md) v5 | 58.41% | 3.28% | 5.92% | 94.29% | 35.18% | — |
| [RottenTomatoes → IMDb](reverse/RottenTomatoes_to_IMDb/report.md) v5 | 44.80% | 87.84% | 72.05% | 77.60% | 79.74% | — |
| [Yelp → TripAdvisor](forward/Yelp_to_TripAdvisor/report.md) v5 | 68.67% | 90.44% | 69.20% | 91.46% | 64.48% | — |
| [TripAdvisor → Yelp](reverse/TripAdvisor_to_Yelp/report.md) v4 | 81.37% | 44.97% | 55.82% | 90.17% | 89.52% | — |
| [AGNews → HuffPost](forward/AGNews_to_HuffPost/report.md) v5 | 61.25% | 38.78% | 45.74% | 82.06% | 74.27% | — |
| [HuffPost → AGNews](reverse/HuffPost_to_AGNews/report.md) v5 | 53.51% | 48.18% | 55.52% | 86.68% | 81.25% | — |
| [EDOS → CMSB](forward/EDOS_to_CMSB/report.md) v4 | 15.19% | 13.44% | 10.81% | 45.71% | 41.55% | — |
| [CMSB → EDOS](reverse/CMSB_to_EDOS/report.md) v5 | 62.11% | 64.00% | 52.06% | 78.40% | 61.60% | — |
| [YCS → JobScams](forward/YCS_to_JobScams/report.md) v5 | 87.00% | 0.70% | 0.65% | 90.00% | — | 弱标签 仅预测 non-scam。非弃权训练弱标签缺少 scam 类，跳过训练。 |
| [JobScams → YCS](reverse/JobScams_to_YCS/report.md) v5 | 22.06% | 0.31% | 0.35% | 50.00% | 30.77% | LR 仅预测 collusion scam |
| **正向均值** | 65.68% | 30.91% | 26.13% | 76.84% | 51.46% | 弱标 7 组，已覆盖 7 组，LR 6 组 |
| **反向均值** | 57.45% | 43.13% | 40.90% | 75.80% | 62.03% | 弱标 7 组，已覆盖 7 组，LR 7 组 |
| **全部均值** | 61.56% | 37.02% | 33.51% | 76.32% | 57.15% | 弱标 14 组，已覆盖 14 组，LR 13 组 |
