# no_overfit_guard 四轮本域结果

每轮依据开发集简单多数票的净收益验收。两种聚合方式共用四轮后的保留版。覆盖率按非弃权输出计，全量 Macro-F1 和准确率计入弃权。仅使用训练集非弃权弱标签拟合 TF-IDF 和逻辑回归，按验证集选 C。缺类时跳过下游训练，均值按有结果的任务等权计算。

## simple_vote

| 任务 | 保留版 | LF 数 | 覆盖率 | 弱标签 F1 | 弱标签准确率 | 已覆盖准确率 | LR F1 | LR 准确率 | LR 训练量 | 备注 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS](SMS/versions/v5/simple_vote/report.md) | v5 | 24 | 75.60% | 88.05% | 74.80% | 98.94% | 97.31% | 98.80% | [3441 / 4571](SMS/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [YouTube](YouTube/versions/v5/simple_vote/report.md) | v5 | 23 | 89.20% | 88.91% | 84.80% | 95.07% | 92.27% | 92.40% | [1214 / 1686](YouTube/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [IMDb](IMDb/versions/v5/simple_vote/report.md) | v5 | 21 | 65.16% | 66.84% | 55.72% | 85.51% | 80.34% | 80.84% | [13204 / 20000](IMDb/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [Yelp](Yelp/versions/v5/simple_vote/report.md) | v5 | 22 | 79.13% | 80.82% | 72.76% | 91.95% | 92.12% | 92.16% | [23135 / 30400](Yelp/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [AGnews](AGnews/versions/v5/simple_vote/report.md) | v5 | 27 | 65.84% | 69.67% | 57.89% | 87.93% | 84.19% | 84.12% | [63975 / 96000](AGnews/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [EDOS](EDOS/versions/v5/simple_vote/report.md) | v5 | 20 | 16.43% | 21.66% | 14.55% | 88.58% | 59.84% | 76.12% | [2494 / 14000](EDOS/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [Youtube_Collusion_Scam](Youtube_Collusion_Scam/versions/v5/simple_vote/report.md) | v5 | 21 | 78.40% | 83.79% | 74.65% | 95.21% | 94.70% | 94.84% | [937 / 1256](Youtube_Collusion_Scam/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [sentube_en](sentube_en/versions/v5/simple_vote/report.md) | v5 | 25 | 49.25% | 62.86% | 48.44% | 98.35% | 78.90% | 98.63% | [5738 / 11317](sentube_en/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [rotten_tomatoes](rotten_tomatoes/versions/v5/simple_vote/report.md) | v5 | 21 | 44.18% | 47.80% | 34.62% | 78.34% | 70.39% | 70.64% | [3814 / 8526](rotten_tomatoes/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [tripadvisor](tripadvisor/versions/v5/simple_vote/report.md) | v5 | 21 | 84.63% | 80.78% | 78.43% | 92.68% | 91.58% | 95.47% | [10837 / 12815](tripadvisor/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [huffpost_4](huffpost_4/versions/v5/simple_vote/report.md) | v5 | 27 | 48.82% | 58.12% | 43.45% | 89.00% | 79.56% | 79.73% | [6400 / 13037](huffpost_4/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [cmsb_en](cmsb_en/versions/v5/simple_vote/report.md) | v5 | 26 | 36.85% | 42.57% | 30.13% | 81.77% | 63.93% | 67.37% | [674 / 1823](cmsb_en/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [job_scams](job_scams/versions/v5/simple_vote/report.md) | v5 | 11 | 69.02% | 48.31% | 66.71% | 96.66% | 57.07% | 95.10% | [7846 / 11318](job_scams/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| **均值** | — | — | 61.73% | 64.63% | 56.69% | 90.77% | 80.17% | 86.63% | — | 弱标签 13 项，LR 13 项 |

## Snorkel

| 任务 | 保留版 | LF 数 | 覆盖率 | 弱标签 F1 | 弱标签准确率 | 已覆盖准确率 | LR F1 | LR 准确率 | LR 训练量 | 备注 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS](SMS/versions/v5/Snorkel/report.md) | v5 | 24 | 76.00% | 88.21% | 75.20% | 98.95% | 97.31% | 98.80% | [3466 / 4571](SMS/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [YouTube](YouTube/versions/v5/Snorkel/report.md) | v5 | 23 | 89.60% | 88.28% | 84.40% | 94.20% | 91.43% | 91.60% | [1232 / 1686](YouTube/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [IMDb](IMDb/versions/v5/Snorkel/report.md) | v5 | 21 | 66.92% | 67.23% | 56.52% | 84.46% | 81.39% | 81.76% | [13548 / 20000](IMDb/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [Yelp](Yelp/versions/v5/Snorkel/report.md) | v5 | 22 | 82.34% | 81.11% | 74.24% | 90.16% | 92.39% | 92.42% | [24012 / 30400](Yelp/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [AGnews](AGnews/versions/v5/Snorkel/report.md) | v5 | 27 | 69.18% | 69.17% | 58.62% | 84.73% | 83.36% | 83.27% | [66602 / 96000](AGnews/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [EDOS](EDOS/versions/v5/Snorkel/report.md) | v5 | 20 | 16.70% | 16.25% | 13.85% | 82.93% | 44.08% | 75.98% | [2524 / 14000](EDOS/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [Youtube_Collusion_Scam](Youtube_Collusion_Scam/versions/v5/Snorkel/report.md) | v5 | 21 | 79.66% | 84.89% | 76.06% | 95.48% | 96.00% | 96.09% | [942 / 1256](Youtube_Collusion_Scam/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [sentube_en](sentube_en/versions/v5/Snorkel/report.md) | v5 | 25 | 49.41% | 52.60% | 48.38% | 97.92% | 67.21% | 98.28% | [5767 / 11317](sentube_en/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [rotten_tomatoes](rotten_tomatoes/versions/v5/Snorkel/report.md) | v5 | 21 | 45.68% | 48.96% | 35.74% | 78.23% | 71.54% | 71.76% | [3926 / 8526](rotten_tomatoes/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [tripadvisor](tripadvisor/versions/v5/Snorkel/report.md) | v5 | 21 | 89.19% | 80.73% | 82.58% | 92.59% | 89.10% | 94.37% | [11430 / 12815](tripadvisor/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [huffpost_4](huffpost_4/versions/v5/Snorkel/report.md) | v5 | 27 | 50.38% | 57.90% | 43.82% | 86.99% | 78.99% | 79.08% | [6621 / 13037](huffpost_4/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [cmsb_en](cmsb_en/versions/v5/Snorkel/report.md) | v5 | 26 | 37.04% | 39.25% | 27.06% | 73.06% | 61.66% | 61.80% | [684 / 1823](cmsb_en/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [job_scams](job_scams/versions/v5/Snorkel/report.md) | v5 | 11 | 70.91% | 44.45% | 68.81% | 97.04% | 52.19% | 95.94% | [8012 / 11318](job_scams/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| **均值** | — | — | 63.31% | 63.00% | 57.33% | 88.98% | 77.43% | 86.24% | — | 弱标签 13 项，LR 13 项 |
