# joint_agent 四轮本域结果

每轮依据开发集简单多数票的净收益验收。两种聚合方式共用四轮后的保留版。覆盖率按非弃权输出计，全量 Macro-F1 和准确率计入弃权。仅使用训练集非弃权弱标签拟合 TF-IDF 和逻辑回归，按验证集选 C。缺类时跳过下游训练，均值按有结果的任务等权计算。

## simple_vote

| 任务 | 保留版 | LF 数 | 覆盖率 | 弱标签 F1 | 弱标签准确率 | 已覆盖准确率 | LR F1 | LR 准确率 | LR 训练量 | 备注 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS](SMS/versions/v5/simple_vote/report.md) | v5 | 21 | 58.00% | 77.85% | 57.80% | 99.66% | 95.89% | 98.20% | [2744 / 4571](SMS/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [YouTube](YouTube/versions/v5/simple_vote/report.md) | v5 | 18 | 74.80% | 83.03% | 73.20% | 97.86% | 92.27% | 92.40% | [1057 / 1686](YouTube/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [IMDb](IMDb/versions/v5/simple_vote/report.md) | v5 | 23 | 51.72% | 60.04% | 45.68% | 88.32% | 84.02% | 84.16% | [10109 / 20000](IMDb/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [Yelp](Yelp/versions/v4/simple_vote/report.md) | v4 | 18 | 65.13% | 68.18% | 58.11% | 89.21% | 84.71% | 85.18% | [18733 / 30400](Yelp/versions/v4/simple_vote/tfidf_lr_results/report.md) | — |
| [AGnews](AGnews/versions/v5/simple_vote/report.md) | v5 | 25 | 57.62% | 64.83% | 51.13% | 88.75% | 84.20% | 84.03% | [57397 / 96000](AGnews/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [EDOS](EDOS/versions/v5/simple_vote/report.md) | v5 | 21 | 56.35% | 51.27% | 47.33% | 83.98% | 63.79% | 80.33% | [8070 / 14000](EDOS/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [Youtube_Collusion_Scam](Youtube_Collusion_Scam/versions/v5/simple_vote/report.md) | v5 | 19 | 71.99% | 80.39% | 68.70% | 95.43% | 97.29% | 97.34% | [875 / 1256](Youtube_Collusion_Scam/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [sentube_en](sentube_en/versions/v5/simple_vote/report.md) | v5 | 20 | 54.12% | 67.51% | 53.56% | 98.96% | 79.65% | 98.63% | [6304 / 11317](sentube_en/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [rotten_tomatoes](rotten_tomatoes/versions/v5/simple_vote/report.md) | v5 | 21 | 45.50% | 49.03% | 36.12% | 79.38% | 66.59% | 68.39% | [3845 / 8526](rotten_tomatoes/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [tripadvisor](tripadvisor/versions/v5/simple_vote/report.md) | v5 | 23 | 84.49% | 81.70% | 79.06% | 93.57% | 91.98% | 95.52% | [10725 / 12815](tripadvisor/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [huffpost_4](huffpost_4/versions/v5/simple_vote/report.md) | v5 | 26 | 54.24% | 61.81% | 47.72% | 87.97% | 80.50% | 80.69% | [7091 / 13037](huffpost_4/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [cmsb_en](cmsb_en/versions/v5/simple_vote/report.md) | v5 | 22 | 44.72% | 44.87% | 35.70% | 79.83% | 59.08% | 64.88% | [840 / 1823](cmsb_en/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [job_scams](job_scams/versions/v5/simple_vote/report.md) | v5 | 16 | 65.38% | 53.23% | 63.78% | 97.54% | 65.32% | 96.50% | [7490 / 11318](job_scams/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| **均值** | — | — | 60.31% | 64.90% | 55.22% | 90.81% | 80.41% | 86.63% | — | 弱标签 13 项，LR 13 项 |

## Snorkel

| 任务 | 保留版 | LF 数 | 覆盖率 | 弱标签 F1 | 弱标签准确率 | 已覆盖准确率 | LR F1 | LR 准确率 | LR 训练量 | 备注 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS](SMS/versions/v5/Snorkel/report.md) | v5 | 21 | 58.80% | 75.52% | 57.20% | 97.28% | 87.13% | 95.00% | [2777 / 4571](SMS/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [YouTube](YouTube/versions/v5/Snorkel/report.md) | v5 | 18 | 75.20% | 81.85% | 72.40% | 96.28% | 91.43% | 91.60% | [1075 / 1686](YouTube/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [IMDb](IMDb/versions/v5/Snorkel/report.md) | v5 | 23 | 52.60% | 59.48% | 45.56% | 86.62% | 83.14% | 83.32% | [10250 / 20000](IMDb/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [Yelp](Yelp/versions/v4/Snorkel/report.md) | v4 | 18 | 66.79% | 67.48% | 58.18% | 87.12% | 82.40% | 83.08% | [19221 / 30400](Yelp/versions/v4/Snorkel/tfidf_lr_results/report.md) | — |
| [AGnews](AGnews/versions/v5/Snorkel/report.md) | v5 | 25 | 60.72% | 65.37% | 52.60% | 86.62% | 83.66% | 83.49% | [60136 / 96000](AGnews/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [EDOS](EDOS/versions/v5/Snorkel/report.md) | v5 | 21 | 57.27% | 51.79% | 48.00% | 83.81% | 63.84% | 80.58% | [8183 / 14000](EDOS/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [Youtube_Collusion_Scam](Youtube_Collusion_Scam/versions/v5/Snorkel/report.md) | v5 | 19 | 74.18% | 80.71% | 69.80% | 94.09% | 96.64% | 96.71% | [892 / 1256](Youtube_Collusion_Scam/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [sentube_en](sentube_en/versions/v5/Snorkel/report.md) | v5 | 20 | 54.27% | 58.35% | 53.31% | 98.22% | 66.43% | 98.28% | [6318 / 11317](sentube_en/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [rotten_tomatoes](rotten_tomatoes/versions/v5/Snorkel/report.md) | v5 | 21 | 47.28% | 49.88% | 37.05% | 78.37% | 67.66% | 68.76% | [3969 / 8526](rotten_tomatoes/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [tripadvisor](tripadvisor/versions/v5/Snorkel/report.md) | v5 | 23 | 88.64% | 80.84% | 82.36% | 92.91% | 85.90% | 93.09% | [11282 / 12815](tripadvisor/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [huffpost_4](huffpost_4/versions/v5/Snorkel/report.md) | v5 | 26 | 55.59% | 62.21% | 48.47% | 87.20% | 80.20% | 80.53% | [7324 / 13037](huffpost_4/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [cmsb_en](cmsb_en/versions/v5/Snorkel/report.md) | v5 | 22 | 45.68% | 40.57% | 30.90% | 67.65% | 60.42% | 62.19% | [848 / 1823](cmsb_en/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [job_scams](job_scams/versions/v5/Snorkel/report.md) | v5 | 16 | 65.73% | 47.08% | 63.85% | 97.13% | 55.25% | 96.08% | [7526 / 11318](job_scams/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| **均值** | — | — | 61.75% | 63.16% | 55.36% | 88.71% | 77.24% | 85.59% | — | 弱标签 13 项，LR 13 项 |
