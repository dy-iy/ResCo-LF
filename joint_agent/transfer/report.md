# joint_agent 四轮双向迁移

已通过校验的方向为 14/14。各方向等权。覆盖率为聚合后给出标签的测试样本比例，F1 为全量 Macro-F1，弃权计入真实类别的漏判。单类预测计入结果，缺类无法训练的方向只从 LR 均值中剔除。

每项仅用源验证集的前四次决策选定脚本，原样迁移。多数票直接应用，Snorkel 使用目标验证集类别先验，在目标训练投票上拟合。TF-IDF + LR 在非弃权目标训练样本上拟合，并用目标验证集从 0.1、1、10 中选 C。测试标签仅用于评价和诊断。

[机器可读结果](summary.json)

## simple_vote

| 方向与源版本 | 源域弱标 F1 | 目标覆盖率 | 目标弱标 F1 | 已覆盖准确率 | 目标 LR F1 | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS → YouTube](forward/SMS_to_YouTube/report.md) v5 | 77.85% | 22.40% | 9.47% | 25.00% | 38.20% | — |
| [YouTube → SMS](reverse/YouTube_to_SMS/report.md) v5 | 83.03% | 16.40% | 25.35% | 95.12% | 67.51% | — |
| [YouTube → SenTube](forward/YouTube_to_SenTube/report.md) v5 | 83.03% | 32.47% | 36.32% | 96.25% | 74.08% | — |
| [SenTube → YouTube](reverse/SenTube_to_YouTube/report.md) v5 | 67.51% | 38.80% | 31.56% | 63.92% | 44.11% | — |
| [IMDb → RottenTomatoes](forward/IMDb_to_RottenTomatoes/report.md) v5 | 60.04% | 1.69% | 3.14% | 94.44% | 33.33% | LR 仅预测 positive |
| [RottenTomatoes → IMDb](reverse/RottenTomatoes_to_IMDb/report.md) v5 | 49.03% | 87.68% | 74.53% | 80.20% | 81.18% | — |
| [Yelp → TripAdvisor](forward/Yelp_to_TripAdvisor/report.md) v4 | 68.18% | 72.83% | 65.90% | 94.49% | 73.97% | — |
| [TripAdvisor → Yelp](reverse/TripAdvisor_to_Yelp/report.md) v5 | 81.70% | 43.61% | 55.24% | 90.83% | 89.68% | — |
| [AGNews → HuffPost](forward/AGNews_to_HuffPost/report.md) v5 | 64.83% | 33.75% | 43.57% | 84.65% | 73.40% | — |
| [HuffPost → AGNews](reverse/HuffPost_to_AGNews/report.md) v5 | 61.81% | 57.24% | 61.77% | 84.83% | 81.58% | — |
| [EDOS → CMSB](forward/EDOS_to_CMSB/report.md) v5 | 51.27% | 67.18% | 33.99% | 56.00% | 35.16% | — |
| [CMSB → EDOS](reverse/CMSB_to_EDOS/report.md) v5 | 44.87% | 10.17% | 12.02% | 75.68% | 49.61% | — |
| [YCS → JobScams](forward/YCS_to_JobScams/report.md) v5 | 80.39% | 0.00% | 0.00% | — | — | 测试集全部弃权。非弃权训练弱标签缺少 non-scam 类，跳过训练。 |
| [JobScams → YCS](reverse/JobScams_to_YCS/report.md) v5 | 53.23% | 3.60% | 0.53% | 8.70% | 35.71% | LR 仅预测 no collusion scam |
| **正向均值** | 69.37% | 32.90% | 27.48% | 75.14% | 54.69% | 弱标 7 组，已覆盖 6 组，LR 6 组 |
| **反向均值** | 63.02% | 36.79% | 37.29% | 71.32% | 64.20% | 弱标 7 组，已覆盖 7 组，LR 7 组 |
| **全部均值** | 66.20% | 34.84% | 32.38% | 73.08% | 59.81% | 弱标 14 组，已覆盖 13 组，LR 13 组 |

## Snorkel

| 方向与源版本 | 源域弱标 F1 | 目标覆盖率 | 目标弱标 F1 | 已覆盖准确率 | 目标 LR F1 | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS → YouTube](forward/SMS_to_YouTube/report.md) v5 | 75.52% | 22.80% | 3.70% | 12.28% | 34.55% | 弱标签 仅预测 ham。LR 仅预测 ham |
| [YouTube → SMS](reverse/YouTube_to_SMS/report.md) v5 | 81.85% | 16.40% | 13.59% | 85.37% | 46.41% | 弱标签 仅预测 ham。LR 仅预测 ham |
| [YouTube → SenTube](forward/YouTube_to_SenTube/report.md) v5 | 81.85% | 32.63% | 30.90% | 98.18% | 49.46% | LR 仅预测 non-spam |
| [SenTube → YouTube](reverse/SenTube_to_YouTube/report.md) v5 | 58.35% | 39.60% | 32.98% | 64.65% | 44.11% | — |
| [IMDb → RottenTomatoes](forward/IMDb_to_RottenTomatoes/report.md) v5 | 59.48% | 1.69% | 3.14% | 94.44% | 33.33% | LR 仅预测 positive |
| [RottenTomatoes → IMDb](reverse/RottenTomatoes_to_IMDb/report.md) v5 | 49.88% | 95.32% | 76.78% | 78.77% | 83.47% | — |
| [Yelp → TripAdvisor](forward/Yelp_to_TripAdvisor/report.md) v4 | 67.48% | 73.84% | 64.72% | 93.64% | 69.22% | — |
| [TripAdvisor → Yelp](reverse/TripAdvisor_to_Yelp/report.md) v5 | 80.84% | 44.50% | 55.90% | 90.66% | 88.36% | — |
| [AGNews → HuffPost](forward/AGNews_to_HuffPost/report.md) v5 | 65.37% | 35.02% | 44.03% | 83.28% | 73.60% | — |
| [HuffPost → AGNews](reverse/HuffPost_to_AGNews/report.md) v5 | 62.21% | 59.05% | 61.51% | 82.92% | 80.41% | — |
| [EDOS → CMSB](forward/EDOS_to_CMSB/report.md) v5 | 51.79% | 67.75% | 33.46% | 55.24% | 35.16% | — |
| [CMSB → EDOS](reverse/CMSB_to_EDOS/report.md) v5 | 40.57% | 10.27% | 8.23% | 68.86% | 43.10% | LR 仅预测 not sexist |
| [YCS → JobScams](forward/YCS_to_JobScams/report.md) v5 | 80.71% | 0.00% | 0.00% | — | — | 测试集全部弃权。非弃权训练弱标签缺少 scam 类，跳过训练。 |
| [JobScams → YCS](reverse/JobScams_to_YCS/report.md) v5 | 47.08% | 3.60% | 0.79% | 13.04% | — | 弱标签 仅预测 no collusion scam。非弃权训练弱标签缺少 collusion scam 类，跳过训练。 |
| **正向均值** | 68.88% | 33.39% | 25.71% | 72.85% | 49.22% | 弱标 7 组，已覆盖 6 组，LR 6 组 |
| **反向均值** | 60.11% | 38.39% | 35.68% | 69.18% | 64.31% | 弱标 7 组，已覆盖 7 组，LR 6 组 |
| **全部均值** | 64.50% | 35.89% | 30.69% | 70.87% | 56.77% | 弱标 14 组，已覆盖 13 组，LR 12 组 |
