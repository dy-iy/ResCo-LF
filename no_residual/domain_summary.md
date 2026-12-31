# no_residual 四轮本域结果

每轮依据开发集简单多数票的净收益验收。两种聚合方式共用四轮后的保留版。覆盖率按非弃权输出计，全量 Macro-F1 和准确率计入弃权。仅使用训练集非弃权弱标签拟合 TF-IDF 和逻辑回归，按验证集选 C。缺类时跳过下游训练，均值按有结果的任务等权计算。

## simple_vote

| 任务 | 保留版 | LF 数 | 覆盖率 | 弱标签 F1 | 弱标签准确率 | 已覆盖准确率 | LR F1 | LR 准确率 | LR 训练量 | 备注 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS](SMS/versions/v4/simple_vote/report.md) | v4 | 17 | 77.20% | 88.21% | 76.80% | 99.48% | 96.37% | 98.40% | [3479 / 4571](SMS/versions/v4/simple_vote/tfidf_lr_results/report.md) | — |
| [YouTube](YouTube/versions/v5/simple_vote/report.md) | v5 | 15 | 70.80% | 82.00% | 70.00% | 98.87% | 93.93% | 94.00% | [992 / 1686](YouTube/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [IMDb](IMDb/versions/v5/simple_vote/report.md) | v5 | 18 | 48.52% | 58.03% | 43.16% | 88.95% | 85.11% | 85.12% | [9749 / 20000](IMDb/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [Yelp](Yelp/versions/v5/simple_vote/report.md) | v5 | 24 | 66.55% | 70.71% | 60.05% | 90.23% | 88.95% | 89.11% | [18940 / 30400](Yelp/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [AGnews](AGnews/versions/v5/simple_vote/report.md) | v5 | 23 | 58.31% | 64.72% | 51.18% | 87.78% | 84.42% | 84.44% | [56954 / 96000](AGnews/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [EDOS](EDOS/versions/v4/simple_vote/report.md) | v4 | 19 | 17.15% | 29.33% | 14.82% | 86.44% | 55.89% | 58.23% | [2383 / 14000](EDOS/versions/v4/simple_vote/tfidf_lr_results/report.md) | — |
| [Youtube_Collusion_Scam](Youtube_Collusion_Scam/versions/v5/simple_vote/report.md) | v5 | 19 | 84.98% | 86.65% | 79.97% | 94.11% | 94.37% | 94.52% | [1009 / 1256](Youtube_Collusion_Scam/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [sentube_en](sentube_en/versions/v5/simple_vote/report.md) | v5 | 15 | 77.26% | 77.50% | 76.89% | 99.52% | 80.22% | 98.69% | [8525 / 11317](sentube_en/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [rotten_tomatoes](rotten_tomatoes/versions/v5/simple_vote/report.md) | v5 | 20 | 38.93% | 44.96% | 31.52% | 80.96% | 67.52% | 68.29% | [3284 / 8526](rotten_tomatoes/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [tripadvisor](tripadvisor/versions/v4/simple_vote/report.md) | v4 | 15 | 82.69% | 81.90% | 79.93% | 96.66% | 90.12% | 94.87% | [10451 / 12815](tripadvisor/versions/v4/simple_vote/tfidf_lr_results/report.md) | — |
| [huffpost_4](huffpost_4/versions/v5/simple_vote/report.md) | v5 | 24 | 41.60% | 53.20% | 37.11% | 89.22% | 80.59% | 80.67% | [5436 / 13037](huffpost_4/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [cmsb_en](cmsb_en/versions/v5/simple_vote/report.md) | v5 | 23 | 59.12% | 61.36% | 49.90% | 84.42% | 75.07% | 75.43% | [1130 / 1823](cmsb_en/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [job_scams](job_scams/versions/v5/simple_vote/report.md) | v5 | 8 | 23.57% | 25.01% | 21.96% | 93.18% | 53.65% | 95.94% | [2511 / 11318](job_scams/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| **均值** | — | — | 57.44% | 63.35% | 53.33% | 91.52% | 80.48% | 85.98% | — | 弱标签 13 项，LR 13 项 |

## Snorkel

| 任务 | 保留版 | LF 数 | 覆盖率 | 弱标签 F1 | 弱标签准确率 | 已覆盖准确率 | LR F1 | LR 准确率 | LR 训练量 | 备注 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS](SMS/versions/v4/Snorkel/report.md) | v4 | 17 | 77.60% | 88.22% | 77.00% | 99.23% | 95.89% | 98.20% | [3491 / 4571](SMS/versions/v4/Snorkel/tfidf_lr_results/report.md) | — |
| [YouTube](YouTube/versions/v5/Snorkel/report.md) | v5 | 15 | 72.00% | 81.00% | 69.60% | 96.67% | 94.34% | 94.40% | [1017 / 1686](YouTube/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [IMDb](IMDb/versions/v5/Snorkel/report.md) | v5 | 18 | 49.72% | 58.41% | 43.84% | 88.17% | 84.47% | 84.52% | [9990 / 20000](IMDb/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [Yelp](Yelp/versions/v5/Snorkel/report.md) | v5 | 24 | 69.34% | 68.67% | 59.63% | 86.00% | 84.25% | 84.66% | [19680 / 30400](Yelp/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [AGnews](AGnews/versions/v5/Snorkel/report.md) | v5 | 23 | 60.33% | 61.25% | 49.17% | 81.49% | 79.46% | 79.86% | [59021 / 96000](AGnews/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [EDOS](EDOS/versions/v4/Snorkel/report.md) | v4 | 19 | 17.22% | 15.19% | 11.03% | 64.01% | 45.42% | 76.22% | [2397 / 14000](EDOS/versions/v4/Snorkel/tfidf_lr_results/report.md) | — |
| [Youtube_Collusion_Scam](Youtube_Collusion_Scam/versions/v5/Snorkel/report.md) | v5 | 19 | 85.76% | 87.00% | 80.59% | 93.98% | 94.70% | 94.84% | [1018 / 1256](Youtube_Collusion_Scam/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [sentube_en](sentube_en/versions/v5/Snorkel/report.md) | v5 | 15 | 77.42% | 57.28% | 76.20% | 98.43% | 63.11% | 98.16% | [8539 / 11317](sentube_en/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [rotten_tomatoes](rotten_tomatoes/versions/v5/Snorkel/report.md) | v5 | 20 | 40.15% | 44.80% | 31.71% | 78.97% | 66.93% | 68.01% | [3371 / 8526](rotten_tomatoes/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [tripadvisor](tripadvisor/versions/v4/Snorkel/report.md) | v4 | 15 | 86.67% | 81.37% | 82.41% | 95.09% | 87.89% | 93.94% | [10949 / 12815](tripadvisor/versions/v4/Snorkel/tfidf_lr_results/report.md) | — |
| [huffpost_4](huffpost_4/versions/v5/Snorkel/report.md) | v5 | 24 | 42.48% | 53.51% | 37.59% | 88.50% | 80.44% | 80.50% | [5579 / 13037](huffpost_4/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [cmsb_en](cmsb_en/versions/v5/Snorkel/report.md) | v5 | 23 | 60.08% | 62.11% | 50.67% | 84.35% | 75.54% | 75.82% | [1163 / 1823](cmsb_en/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [job_scams](job_scams/versions/v5/Snorkel/report.md) | v5 | 8 | 23.92% | 22.06% | 22.66% | 94.74% | 52.19% | 95.94% | [2531 / 11318](job_scams/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| **均值** | — | — | 58.67% | 60.07% | 53.24% | 88.43% | 77.28% | 86.54% | — | 弱标签 13 项，LR 13 项 |
