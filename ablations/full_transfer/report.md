# full 四轮双向迁移

已通过校验的方向为 14/14。各方向等权。覆盖率为聚合后给出标签的测试样本比例，F1 为全量 Macro-F1，弃权计入真实类别的漏判。单类预测计入结果，缺类无法训练的方向只从 LR 均值中剔除。

每项仅用源验证集的前四次决策选定脚本，原样迁移。多数票直接应用，Snorkel 使用目标验证集类别先验，在目标训练投票上拟合。TF-IDF + LR 在非弃权目标训练样本上拟合，并用目标验证集从 0.1、1、10 中选 C。测试标签仅用于评价和诊断。

[机器可读结果](summary.json)

## simple_vote

| 方向与源版本 | 源域弱标 F1 | 目标覆盖率 | 目标弱标 F1 | 已覆盖准确率 | 目标 LR F1 | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS → YouTube](forward/SMS_to_YouTube/report.md) v5 | 84.60% | 36.00% | 19.39% | 46.67% | 39.08% | — |
| [YouTube → SMS](reverse/YouTube_to_SMS/report.md) v5 | 82.88% | 11.40% | 20.09% | 94.74% | 78.11% | — |
| [YouTube → SenTube](forward/YouTube_to_SenTube/report.md) v5 | 82.88% | 23.96% | 35.86% | 95.57% | 73.89% | — |
| [SenTube → YouTube](reverse/SenTube_to_YouTube/report.md) v5 | 68.71% | 34.00% | 40.33% | 82.35% | 71.12% | — |
| [IMDb → RottenTomatoes](forward/IMDb_to_RottenTomatoes/report.md) v4 | 71.75% | 3.56% | 5.97% | 86.84% | 59.42% | — |
| [RottenTomatoes → IMDb](reverse/RottenTomatoes_to_IMDb/report.md) v4 | 41.59% | 79.96% | 71.53% | 80.79% | 80.06% | — |
| [Yelp → TripAdvisor](forward/Yelp_to_TripAdvisor/report.md) v5 | 71.74% | 74.19% | 67.35% | 92.93% | 85.70% | — |
| [TripAdvisor → Yelp](reverse/TripAdvisor_to_Yelp/report.md) v5 | 82.64% | 45.55% | 56.32% | 90.47% | 91.47% | — |
| [AGNews → HuffPost](forward/AGNews_to_HuffPost/report.md) v5 | 57.38% | 25.32% | 34.89% | 85.37% | 73.89% | — |
| [HuffPost → AGNews](reverse/HuffPost_to_AGNews/report.md) v5 | 56.00% | 43.28% | 53.17% | 88.20% | 83.14% | — |
| [EDOS → CMSB](forward/EDOS_to_CMSB/report.md) v5 | 28.23% | 24.95% | 18.38% | 54.62% | 34.71% | LR 仅预测 non-sexist |
| [CMSB → EDOS](reverse/CMSB_to_EDOS/report.md) v5 | 41.62% | 4.83% | 8.03% | 70.47% | 58.09% | — |
| [YCS → JobScams](forward/YCS_to_JobScams/report.md) v5 | 77.19% | 6.08% | 5.05% | 83.91% | 48.93% | LR 仅预测 non-scam |
| [JobScams → YCS](reverse/JobScams_to_YCS/report.md) v5 | 53.70% | 9.86% | 2.84% | 15.87% | 35.71% | LR 仅预测 no collusion scam |
| **正向均值** | 67.68% | 27.72% | 26.70% | 77.99% | 59.38% | 弱标 7 组，已覆盖 7 组，LR 7 组 |
| **反向均值** | 61.02% | 32.70% | 36.04% | 74.70% | 71.10% | 弱标 7 组，已覆盖 7 组，LR 7 组 |
| **全部均值** | 64.35% | 30.21% | 31.37% | 76.34% | 65.24% | 弱标 14 组，已覆盖 14 组，LR 14 组 |

## Snorkel

| 方向与源版本 | 源域弱标 F1 | 目标覆盖率 | 目标弱标 F1 | 已覆盖准确率 | 目标 LR F1 | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS → YouTube](forward/SMS_to_YouTube/report.md) v5 | 84.01% | 36.00% | 17.86% | 42.22% | 40.97% | — |
| [YouTube → SMS](reverse/YouTube_to_SMS/report.md) v5 | 78.06% | 11.40% | 9.59% | 82.46% | 46.41% | 弱标签 仅预测 ham。LR 仅预测 ham |
| [YouTube → SenTube](forward/YouTube_to_SenTube/report.md) v5 | 78.06% | 24.02% | 28.17% | 97.53% | 52.34% | — |
| [SenTube → YouTube](reverse/SenTube_to_YouTube/report.md) v5 | 54.05% | 34.00% | 38.86% | 80.00% | 68.44% | — |
| [IMDb → RottenTomatoes](forward/IMDb_to_RottenTomatoes/report.md) v4 | 72.32% | 3.56% | 5.97% | 86.84% | 59.08% | — |
| [RottenTomatoes → IMDb](reverse/RottenTomatoes_to_IMDb/report.md) v4 | 41.81% | 88.44% | 75.66% | 80.60% | 84.50% | — |
| [Yelp → TripAdvisor](forward/Yelp_to_TripAdvisor/report.md) v5 | 70.10% | 77.83% | 58.46% | 90.84% | 56.15% | — |
| [TripAdvisor → Yelp](reverse/TripAdvisor_to_Yelp/report.md) v5 | 82.36% | 46.37% | 56.54% | 89.67% | 91.77% | — |
| [AGNews → HuffPost](forward/AGNews_to_HuffPost/report.md) v5 | 57.78% | 25.94% | 35.22% | 84.68% | 73.50% | — |
| [HuffPost → AGNews](reverse/HuffPost_to_AGNews/report.md) v5 | 56.62% | 44.62% | 53.51% | 87.04% | 83.09% | — |
| [EDOS → CMSB](forward/EDOS_to_CMSB/report.md) v5 | 20.87% | 25.14% | 20.10% | 54.96% | 34.57% | — |
| [CMSB → EDOS](reverse/CMSB_to_EDOS/report.md) v5 | 35.86% | 4.90% | 3.23% | 53.06% | 43.10% | LR 仅预测 not sexist |
| [YCS → JobScams](forward/YCS_to_JobScams/report.md) v5 | 79.69% | 6.08% | 5.83% | 97.70% | — | 弱标签 仅预测 non-scam。非弃权训练弱标签缺少 scam 类，跳过训练。 |
| [JobScams → YCS](reverse/JobScams_to_YCS/report.md) v5 | 49.03% | 10.17% | 1.78% | 10.77% | 35.71% | LR 仅预测 no collusion scam |
| **正向均值** | 66.12% | 28.37% | 24.52% | 79.25% | 52.77% | 弱标 7 组，已覆盖 7 组，LR 6 组 |
| **反向均值** | 56.83% | 34.27% | 34.17% | 69.08% | 64.72% | 弱标 7 组，已覆盖 7 组，LR 7 组 |
| **全部均值** | 61.47% | 31.32% | 29.34% | 74.17% | 59.20% | 弱标 14 组，已覆盖 14 组，LR 13 组 |
