# no_set_level_selection 四轮本域结果

每轮依据开发集简单多数票的净收益验收。两种聚合方式共用四轮后的保留版。覆盖率按非弃权输出计，全量 Macro-F1 和准确率计入弃权。仅使用训练集非弃权弱标签拟合 TF-IDF 和逻辑回归，按验证集选 C。缺类时跳过下游训练，均值按有结果的任务等权计算。

## simple_vote

| 任务 | 保留版 | LF 数 | 覆盖率 | 弱标签 F1 | 弱标签准确率 | 已覆盖准确率 | LR F1 | LR 准确率 | LR 训练量 | 备注 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS](SMS/versions/v5/simple_vote/report.md) | v5 | 25 | 81.20% | 89.97% | 80.00% | 98.52% | 97.80% | 99.00% | [3608 / 4571](SMS/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [YouTube](YouTube/versions/v5/simple_vote/report.md) | v5 | 16 | 59.60% | 71.68% | 57.20% | 95.97% | 91.85% | 92.00% | [889 / 1686](YouTube/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [IMDb](IMDb/versions/v5/simple_vote/report.md) | v5 | 24 | 56.08% | 63.63% | 49.68% | 88.59% | 84.58% | 84.72% | [11106 / 20000](IMDb/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [Yelp](Yelp/versions/v5/simple_vote/report.md) | v5 | 18 | 60.66% | 68.25% | 56.42% | 93.02% | 87.09% | 87.39% | [17096 / 30400](Yelp/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [AGnews](AGnews/versions/v5/simple_vote/report.md) | v5 | 26 | 47.33% | 58.19% | 42.98% | 90.81% | 84.78% | 84.71% | [45508 / 96000](AGnews/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [EDOS](EDOS/versions/v5/simple_vote/report.md) | v5 | 21 | 28.40% | 35.30% | 24.02% | 84.60% | 67.08% | 76.78% | [4112 / 14000](EDOS/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [Youtube_Collusion_Scam](Youtube_Collusion_Scam/versions/v5/simple_vote/report.md) | v5 | 20 | 60.41% | 72.19% | 57.43% | 95.08% | 96.00% | 96.09% | [722 / 1256](Youtube_Collusion_Scam/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [sentube_en](sentube_en/versions/v5/simple_vote/report.md) | v5 | 20 | 46.66% | 64.55% | 46.29% | 99.20% | 79.86% | 98.69% | [5360 / 11317](sentube_en/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [rotten_tomatoes](rotten_tomatoes/versions/v5/simple_vote/report.md) | v5 | 23 | 39.21% | 45.00% | 31.80% | 81.10% | 62.48% | 65.01% | [3179 / 8526](rotten_tomatoes/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [tripadvisor](tripadvisor/versions/v5/simple_vote/report.md) | v5 | 20 | 81.40% | 82.03% | 77.69% | 95.44% | 92.66% | 95.96% | [10390 / 12815](tripadvisor/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [huffpost_4](huffpost_4/versions/v5/simple_vote/report.md) | v5 | 23 | 43.47% | 54.33% | 38.64% | 88.88% | 78.57% | 78.11% | [5756 / 13037](huffpost_4/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [cmsb_en](cmsb_en/versions/v5/simple_vote/report.md) | v5 | 23 | 41.84% | 49.56% | 35.70% | 85.32% | 71.19% | 72.17% | [769 / 1823](cmsb_en/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| [job_scams](job_scams/versions/v5/simple_vote/report.md) | v5 | 19 | 55.31% | 49.17% | 53.57% | 96.84% | 61.96% | 96.01% | [6348 / 11318](job_scams/versions/v5/simple_vote/tfidf_lr_results/report.md) | — |
| **均值** | — | — | 53.97% | 61.84% | 50.11% | 91.80% | 81.22% | 86.66% | — | 弱标签 13 项，LR 13 项 |

## Snorkel

| 任务 | 保留版 | LF 数 | 覆盖率 | 弱标签 F1 | 弱标签准确率 | 已覆盖准确率 | LR F1 | LR 准确率 | LR 训练量 | 备注 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [SMS](SMS/versions/v5/Snorkel/report.md) | v5 | 25 | 81.20% | 89.97% | 80.00% | 98.52% | 97.80% | 99.00% | [3625 / 4571](SMS/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [YouTube](YouTube/versions/v5/Snorkel/report.md) | v5 | 16 | 61.20% | 71.00% | 57.20% | 93.46% | 91.43% | 91.60% | [899 / 1686](YouTube/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [IMDb](IMDb/versions/v5/Snorkel/report.md) | v5 | 24 | 57.36% | 63.24% | 49.80% | 86.82% | 83.46% | 83.68% | [11372 / 20000](IMDb/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [Yelp](Yelp/versions/v5/Snorkel/report.md) | v5 | 18 | 61.87% | 69.10% | 57.37% | 92.73% | 87.81% | 88.08% | [17438 / 30400](Yelp/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [AGnews](AGnews/versions/v5/Snorkel/report.md) | v5 | 26 | 48.65% | 58.58% | 43.68% | 89.79% | 84.38% | 84.25% | [46760 / 96000](AGnews/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [EDOS](EDOS/versions/v5/Snorkel/report.md) | v5 | 21 | 28.73% | 35.13% | 24.10% | 83.90% | 66.84% | 77.35% | [4154 / 14000](EDOS/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [Youtube_Collusion_Scam](Youtube_Collusion_Scam/versions/v5/Snorkel/report.md) | v5 | 20 | 61.19% | 72.79% | 58.22% | 95.14% | 96.97% | 97.03% | [728 / 1256](Youtube_Collusion_Scam/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [sentube_en](sentube_en/versions/v5/Snorkel/report.md) | v5 | 20 | 46.82% | 49.52% | 45.82% | 97.87% | 61.22% | 98.16% | [5380 / 11317](sentube_en/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [rotten_tomatoes](rotten_tomatoes/versions/v5/Snorkel/report.md) | v5 | 23 | 40.43% | 44.81% | 32.08% | 79.35% | 59.63% | 63.23% | [3258 / 8526](rotten_tomatoes/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [tripadvisor](tripadvisor/versions/v5/Snorkel/report.md) | v5 | 20 | 84.95% | 82.48% | 80.17% | 94.37% | 92.76% | 96.01% | [10853 / 12815](tripadvisor/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [huffpost_4](huffpost_4/versions/v5/Snorkel/report.md) | v5 | 23 | 44.87% | 54.91% | 39.42% | 87.85% | 78.50% | 78.01% | [5952 / 13037](huffpost_4/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [cmsb_en](cmsb_en/versions/v5/Snorkel/report.md) | v5 | 23 | 43.38% | 43.01% | 30.90% | 71.24% | 63.79% | 63.92% | [786 / 1823](cmsb_en/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| [job_scams](job_scams/versions/v5/Snorkel/report.md) | v5 | 19 | 56.64% | 44.79% | 54.69% | 96.54% | 55.02% | 95.94% | [6487 / 11318](job_scams/versions/v5/Snorkel/tfidf_lr_results/report.md) | — |
| **均值** | — | — | 55.18% | 59.95% | 50.27% | 89.81% | 78.43% | 85.87% | — | 弱标签 13 项，LR 13 项 |
