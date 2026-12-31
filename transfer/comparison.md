# 双向迁移与同目标本域对照

各列依次给出迁移 / 本域测试结果，Δ 为迁移减本域，单位为百分点。覆盖率指聚合后给出标签的样本比例。弱标签和 TF-IDF + LR 均报告全量 Macro-F1，弃权计入真实类别的漏判。单类预测保留实际分数，跳过的训练记为 —。

正向用旧域规则预测新增数据，反向用新增数据的保留版预测旧域。每行只和同一目标测试集上的本域规则比较。两个方向的测试集和迭代预算不同，均值仅作描述。下游对照只计算双方都训练成功的配对。备注中的单类预测指迁移模型。

[本域迭代](../more_data_benchmark/report.md) · [正向实验](forward/report.md) · [反向实验](reverse/report.md) · [汇总数据](comparison.json)

## simple_vote

| 方向 | 覆盖率 | Δ | 弱标签 F1 | Δ | LR F1 | Δ | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [YouTube → SenTube](forward/YouTube_to_SenTube/report.md) | 23.96% / 54.68% | -30.72 | 35.86% / 68.71% | -32.85 | 73.89% / 80.81% | -6.92 | — |
| [SenTube → YouTube](reverse/SenTube_to_YouTube/report.md) | 34.00% / 74.80% | -40.80 | 40.33% / 82.88% | -42.55 | 71.12% / 93.09% | -21.98 | — |
| [IMDb → Rotten Tomatoes](forward/IMDb_to_RottenTomatoes/report.md) | 3.56% / 35.83% | -32.27 | 5.97% / 41.59% | -35.62 | 59.42% / 63.50% | -4.08 | — |
| [Rotten Tomatoes → IMDb](reverse/RottenTomatoes_to_IMDb/report.md) | 79.96% / 71.16% | +8.80 | 71.53% / 71.75% | -0.22 | 80.06% / 86.31% | -6.25 | — |
| [Yelp → TripAdvisor](forward/Yelp_to_TripAdvisor/report.md) | 84.63% / 87.82% | -3.19 | 73.38% / 82.64% | -9.26 | 80.49% / 91.86% | -11.38 | — |
| [TripAdvisor → Yelp](reverse/TripAdvisor_to_Yelp/report.md) | 45.55% / 72.97% | -27.42 | 56.32% / 75.65% | -19.34 | 91.47% / 91.09% | +0.38 | — |
| [AGNews → HuffPost](forward/AGNews_to_HuffPost/report.md) | 27.15% / 45.73% | -18.58 | 36.83% / 56.00% | -19.17 | 73.71% / 78.00% | -4.29 | — |
| [HuffPost → AGNews](reverse/HuffPost_to_AGNews/report.md) | 43.28% / 52.45% | -9.17 | 53.17% / 62.00% | -8.84 | 83.14% / 85.41% | -2.26 | — |
| [EDOS A → CMSB](forward/EDOS_to_CMSB/report.md) | 58.73% / 39.35% | +19.39 | 37.45% / 41.62% | -4.18 | 34.71% / 64.82% | -30.11 | LR 仅预测 non-sexist |
| [CMSB → EDOS A](reverse/CMSB_to_EDOS/report.md) | 4.83% / 45.85% | -41.02 | 8.03% / 48.53% | -40.50 | 58.09% / 62.98% | -4.89 | — |
| [YCS → Job Scams](forward/YCS_to_JobScams/report.md) | 4.41% / 79.79% | -75.38 | 3.52% / 53.70% | -50.18 | 48.93% / 58.12% | -9.20 | LR 仅预测 non-scam |
| [Job Scams → YCS](reverse/JobScams_to_YCS/report.md) | 9.86% / 71.36% | -61.50 | 2.84% / 81.10% | -78.27 | 35.71% / 96.64% | -60.93 | LR 仅预测 no collusion scam |
| **正向均值** | 33.74% / 57.20% | -23.46 | 32.17% / 57.38% | -25.21 | 61.86% / 72.85% | -11.00 | 弱标签 6 组，LR 6 组 |
| **反向均值** | 36.25% / 64.77% | -28.52 | 38.70% / 70.32% | -31.62 | 69.93% / 85.92% | -15.99 | 弱标签 6 组，LR 6 组 |

## Snorkel

| 方向 | 覆盖率 | Δ | 弱标签 F1 | Δ | LR F1 | Δ | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [YouTube → SenTube](forward/YouTube_to_SenTube/report.md) | 24.02% / 54.74% | -30.72 | 28.17% / 54.05% | -25.88 | 52.34% / 63.11% | -10.78 | — |
| [SenTube → YouTube](reverse/SenTube_to_YouTube/report.md) | 34.00% / 75.60% | -41.60 | 38.86% / 78.06% | -39.20 | 68.44% / 91.43% | -23.00 | — |
| [IMDb → Rotten Tomatoes](forward/IMDb_to_RottenTomatoes/report.md) | 3.56% / 37.05% | -33.49 | 5.97% / 41.81% | -35.84 | 59.08% / 65.03% | -5.95 | — |
| [Rotten Tomatoes → IMDb](reverse/RottenTomatoes_to_IMDb/report.md) | 88.44% / 75.52% | +12.92 | 75.66% / 72.32% | +3.34 | 84.50% / 85.26% | -0.77 | — |
| [Yelp → TripAdvisor](forward/Yelp_to_TripAdvisor/report.md) | 87.00% / 90.93% | -3.93 | 66.02% / 82.36% | -16.35 | 59.33% / 89.94% | -30.61 | — |
| [TripAdvisor → Yelp](reverse/TripAdvisor_to_Yelp/report.md) | 46.37% / 76.39% | -30.03 | 56.54% / 73.01% | -16.47 | 91.77% / 86.13% | +5.64 | — |
| [AGNews → HuffPost](forward/AGNews_to_HuffPost/report.md) | 27.77% / 47.13% | -19.36 | 37.12% / 56.62% | -19.50 | 73.08% / 78.37% | -5.29 | — |
| [HuffPost → AGNews](reverse/HuffPost_to_AGNews/report.md) | 44.62% / 54.73% | -10.12 | 53.51% / 62.15% | -8.64 | 83.09% / 85.03% | -1.94 | — |
| [EDOS A → CMSB](forward/EDOS_to_CMSB/report.md) | 59.12% / 39.92% | +19.19 | 45.47% / 35.86% | +9.60 | 60.73% / 62.98% | -2.25 | — |
| [CMSB → EDOS A](reverse/CMSB_to_EDOS/report.md) | 4.90% / 46.42% | -41.52 | 3.23% / 44.62% | -41.39 | 43.10% / 58.83% | -15.73 | LR 仅预测 not sexist |
| [YCS → Job Scams](forward/YCS_to_JobScams/report.md) | 4.41% / 82.94% | -78.53 | 4.33% / 49.03% | -44.70 | — / 52.19% | — | 弱标签 仅预测 non-scam。非弃权训练弱标签缺少 scam 类，跳过训练。 |
| [Job Scams → YCS](reverse/JobScams_to_YCS/report.md) | 10.17% / 72.93% | -62.75 | 1.78% / 82.04% | -80.25 | 35.71% / 97.29% | -61.57 | LR 仅预测 no collusion scam |
| **正向均值** | 34.31% / 58.79% | -24.47 | 31.18% / 53.29% | -22.11 | 60.91% / 71.89% | -10.97 | 弱标签 6 组，LR 5 组 |
| **反向均值** | 38.08% / 66.93% | -28.85 | 38.26% / 68.70% | -30.44 | 67.77% / 84.00% | -16.23 | 弱标签 6 组，LR 6 组 |
