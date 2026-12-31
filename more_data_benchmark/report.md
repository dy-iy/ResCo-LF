# 六个数据集的本域规则迭代

每个任务从手写规则 v1 开始尝试四轮，拒绝也占一轮。只有验证集多数票的 ΔQ 严格大于当轮门槛，才用候选版替换当前保留版。测试集不参与选版。

下表比较 v1 与最后保留版在本域测试集上的表现。全量 Macro-F1 将弃权计为漏判，输出覆盖率是给出标签的样本比例，已覆盖准确率只统计这些样本。各任务等权。[汇总数据](summary.json)

共运行 24 轮，接受 22 轮，拒绝 2 轮。使用模型 `deepseek-v4-pro`。

| 数据集 | 验收通过 | 保留版 | 规则数 |
| --- | ---: | --- | ---: |
| [sentube_en](sentube_en/report.md) | 4 / 4 | [v5](sentube_en/versions/v5/lfs.py) | 6 → 24 |
| [rotten_tomatoes](rotten_tomatoes/report.md) | 3 / 4 | [v4](rotten_tomatoes/versions/v4/lfs.py) | 6 → 18 |
| [tripadvisor](tripadvisor/report.md) | 4 / 4 | [v5](tripadvisor/versions/v5/lfs.py) | 6 → 21 |
| [huffpost_4](huffpost_4/report.md) | 3 / 4 | [v5](huffpost_4/versions/v5/lfs.py) | 8 → 21 |
| [cmsb_en](cmsb_en/report.md) | 4 / 4 | [v5](cmsb_en/versions/v5/lfs.py) | 8 → 26 |
| [job_scams](job_scams/report.md) | 4 / 4 | [v5](job_scams/versions/v5/lfs.py) | 6 → 14 |

## simple_vote

| 数据集与保留版 | 全量 Macro-F1 | 变化（百分点） | 输出覆盖率 | 已覆盖准确率 |
| --- | ---: | ---: | ---: | ---: |
| [sentube_en · v5](sentube_en/versions/v5/simple_vote/metrics.json) | 27.53% → 68.71% | +41.18 | 8.30% → 54.68% | 97.37% → 99.14% |
| [rotten_tomatoes · v4](rotten_tomatoes/versions/v4/simple_vote/metrics.json) | 14.53% → 41.59% | +27.05 | 9.01% → 35.83% | 88.54% → 80.10% |
| [tripadvisor · v5](tripadvisor/versions/v5/simple_vote/metrics.json) | 46.41% → 82.64% | +36.22 | 40.42% → 87.82% | 94.32% → 94.12% |
| [huffpost_4 · v5](huffpost_4/versions/v5/simple_vote/metrics.json) | 34.32% → 56.00% | +21.68 | 24.70% → 45.73% | 91.63% → 88.84% |
| [cmsb_en · v5](cmsb_en/versions/v5/simple_vote/metrics.json) | 10.54% → 41.62% | +31.08 | 5.76% → 39.35% | 96.67% → 78.54% |
| [job_scams · v5](job_scams/versions/v5/simple_vote/metrics.json) | 17.97% → 53.70% | +35.73 | 17.55% → 79.79% | 96.41% → 95.62% |
| **六任务均值** | 25.22% → 57.38% | +32.16 | 17.62% → 57.20% | 94.16% → 89.39% |

## Snorkel

| 数据集与保留版 | 全量 Macro-F1 | 变化（百分点） | 输出覆盖率 | 已覆盖准确率 |
| --- | ---: | ---: | ---: | ---: |
| [sentube_en · v5](sentube_en/versions/v5/Snorkel/metrics.json) | 16.57% → 54.05% | +37.48 | 8.33% → 54.74% | 94.76% → 98.18% |
| [rotten_tomatoes · v4](rotten_tomatoes/versions/v4/Snorkel/metrics.json) | 14.84% → 41.81% | +26.97 | 9.19% → 37.05% | 88.78% → 78.48% |
| [tripadvisor · v5](tripadvisor/versions/v5/Snorkel/metrics.json) | 41.30% → 82.36% | +41.07 | 41.10% → 90.93% | 92.43% → 93.48% |
| [huffpost_4 · v5](huffpost_4/versions/v5/Snorkel/metrics.json) | 34.49% → 56.62% | +22.13 | 24.95% → 47.13% | 91.39% → 87.92% |
| [cmsb_en · v5](cmsb_en/versions/v5/Snorkel/metrics.json) | 10.54% → 35.86% | +25.32 | 5.76% → 39.92% | 96.67% → 64.42% |
| [job_scams · v5](job_scams/versions/v5/Snorkel/metrics.json) | 18.17% → 49.03% | +30.86 | 17.55% → 82.94% | 97.21% → 95.78% |
| **六任务均值** | 22.65% → 53.29% | +30.64 | 17.81% → 58.79% | 93.54% → 86.38% |

## 验收和模型用量

Q 在每个真实类别内计算（正确数 − 误标数）/ 样本数，再对类别等权平均。六任务共记录 51 次返回，输入 221,365、输出 526,609，共 747,974 Token。

| 数据集 | 父版 → 候选版 | 验证 ΔQ | 门槛 | 决策 | 调用次数 | 输入 Token | 输出 Token | 合计 |
| --- | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| [sentube_en](sentube_en/tokens.csv) | [v1 → v2](sentube_en/versions/v2/results/decision.json) | +0.370721 | 0.01 | 接受 | 2 | 8,515 | 14,673 | 23,188 |
| [sentube_en](sentube_en/tokens.csv) | [v2 → v3](sentube_en/versions/v3/results/decision.json) | +0.176891 | 0.01 | 接受 | 2 | 7,695 | 16,305 | 24,000 |
| [sentube_en](sentube_en/tokens.csv) | [v3 → v4](sentube_en/versions/v4/results/decision.json) | +0.051274 | 0.01 | 接受 | 2 | 7,640 | 13,141 | 20,781 |
| [sentube_en](sentube_en/tokens.csv) | [v4 → v5](sentube_en/versions/v5/results/decision.json) | +0.025159 | 0.01 | 接受 | 2 | 6,731 | 16,371 | 23,102 |
| [rotten_tomatoes](rotten_tomatoes/tokens.csv) | [v1 → v2](rotten_tomatoes/versions/v2/results/decision.json) | +0.120066 | 0.01 | 接受 | 2 | 7,196 | 30,101 | 37,297 |
| [rotten_tomatoes](rotten_tomatoes/tokens.csv) | [v2 → v3](rotten_tomatoes/versions/v3/results/decision.json) | +0.057322 | 0.01 | 接受 | 2 | 8,769 | 31,647 | 40,416 |
| [rotten_tomatoes](rotten_tomatoes/tokens.csv) | [v3 → v4](rotten_tomatoes/versions/v4/results/decision.json) | +0.031934 | 0.01 | 接受 | 2 | 9,318 | 39,350 | 48,668 |
| [rotten_tomatoes](rotten_tomatoes/tokens.csv) | [v4 → v5](rotten_tomatoes/versions/v5/results/decision.json) | +0.008455 | 0.01 | 拒绝 | 2 | 9,597 | 23,591 | 33,188 |
| [tripadvisor](tripadvisor/tokens.csv) | [v1 → v2](tripadvisor/versions/v2/results/decision.json) | +0.227997 | 0.01 | 接受 | 2 | 9,860 | 12,227 | 22,087 |
| [tripadvisor](tripadvisor/tokens.csv) | [v2 → v3](tripadvisor/versions/v3/results/decision.json) | +0.100828 | 0.01 | 接受 | 2 | 10,611 | 20,791 | 31,402 |
| [tripadvisor](tripadvisor/tokens.csv) | [v3 → v4](tripadvisor/versions/v4/results/decision.json) | +0.055737 | 0.01 | 接受 | 2 | 11,348 | 31,385 | 42,733 |
| [tripadvisor](tripadvisor/tokens.csv) | [v4 → v5](tripadvisor/versions/v5/results/decision.json) | +0.010968 | 0.01 | 接受 | 3 | 13,545 | 38,098 | 51,643 |
| [huffpost_4](huffpost_4/tokens.csv) | [v1 → v2](huffpost_4/versions/v2/results/decision.json) | +0.006804 | 0.01 | 拒绝 | 2 | 10,233 | 26,929 | 37,162 |
| [huffpost_4](huffpost_4/tokens.csv) | [v1 → v3](huffpost_4/versions/v3/results/decision.json) | +0.135711 | 0.01 | 接受 | 2 | 10,378 | 22,895 | 33,273 |
| [huffpost_4](huffpost_4/tokens.csv) | [v3 → v4](huffpost_4/versions/v4/results/decision.json) | +0.034286 | 0.01 | 接受 | 2 | 11,419 | 22,734 | 34,153 |
| [huffpost_4](huffpost_4/tokens.csv) | [v4 → v5](huffpost_4/versions/v5/results/decision.json) | +0.014641 | 0.01 | 接受 | 3 | 13,067 | 21,317 | 34,384 |
| [cmsb_en](cmsb_en/tokens.csv) | [v1 → v2](cmsb_en/versions/v2/results/decision.json) | +0.127287 | 0.01 | 接受 | 2 | 5,868 | 17,524 | 23,392 |
| [cmsb_en](cmsb_en/tokens.csv) | [v2 → v3](cmsb_en/versions/v3/results/decision.json) | +0.092659 | 0.01 | 接受 | 2 | 7,503 | 15,258 | 22,761 |
| [cmsb_en](cmsb_en/tokens.csv) | [v3 → v4](cmsb_en/versions/v4/results/decision.json) | +0.034985 | 0.01 | 接受 | 2 | 7,401 | 22,807 | 30,208 |
| [cmsb_en](cmsb_en/tokens.csv) | [v4 → v5](cmsb_en/versions/v5/results/decision.json) | +0.043181 | 0.01 | 接受 | 2 | 7,181 | 15,247 | 22,428 |
| [job_scams](job_scams/tokens.csv) | [v1 → v2](job_scams/versions/v2/results/decision.json) | +0.050684 | 0.01 | 接受 | 2 | 7,878 | 11,141 | 19,019 |
| [job_scams](job_scams/tokens.csv) | [v2 → v3](job_scams/versions/v3/results/decision.json) | +0.026564 | 0.01 | 接受 | 3 | 10,408 | 15,320 | 25,728 |
| [job_scams](job_scams/tokens.csv) | [v3 → v4](job_scams/versions/v4/results/decision.json) | +0.030401 | 0.01 | 接受 | 2 | 9,318 | 20,212 | 29,530 |
| [job_scams](job_scams/tokens.csv) | [v4 → v5](job_scams/versions/v5/results/decision.json) | +0.077639 | 0.01 | 接受 | 2 | 9,886 | 27,545 | 37,431 |
