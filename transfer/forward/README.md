# 六组正向迁移实验

[六方向结果](report.md) · [完整汇总](summary.json) · [冻结清单](manifest.json) · [运行入口](run_transfer.py)

按根目录 [YouTube → SMS](../../YouTube_to_SMS/) 的默认流程，从 `benchmark` 复制六个源任务最后通过验收的 168 条标注函数，在各自目标集上直接执行。多数票和 Snorkel 共用同一份投票矩阵，分别生成弱标签、训练 TF-IDF + 逻辑回归（LR）。规则保持原样，未调用大模型。[双向迁移对照](../comparison.md)列出了迁移结果与目标数据集本域结果的差值。

六个方向的弱标签测试 Macro-F1 等权均值为 **32.17%（多数票）** 和 **31.18%（Snorkel）**。在两种方式都能训练 LR 的五个方向上，下游 Macro-F1 分别为 **64.44%** 和 **60.91%**。

## 数据和源版本

| 方向 | 源 LF | 条数 | 目标类别（按编号从 0 开始） | 训练 | 验证 | 测试 |
| --- | --- | ---: | --- | ---: | ---: | ---: |
| YouTube → [SenTube](../../data/sentube_en/) | [v5](../../benchmark/YouTube/versions/v5/lfs.py) | 20 | non-spam / spam | 11,317 | 1,602 | 3,206 |
| IMDb → [Rotten Tomatoes](../../data/rotten_tomatoes/) | [v4](../../benchmark/IMDb/versions/v4/lfs.py) | 19 | negative / positive | 8,526 | 1,065 | 1,066 |
| Yelp → [TripAdvisor](../../data/tripadvisor/) | [v7](../../benchmark/Yelp/versions/v7/lfs.py) | 33 | negative / positive | 12,815 | 1,830 | 3,662 |
| AGNews → [HuffPost](../../data/huffpost_4/) | [v7](../../benchmark/AGnews/versions/v7/lfs.py) | 36 | World / Sports / Business / Sci/Tech | 13,037 | 1,863 | 3,724 |
| EDOS A → [CMSB](../../data/cmsb_en/) | [v10](../../benchmark/EDOS/versions/v10/lfs.py) | 33 | non-sexist / sexist | 1,823 | 260 | 521 |
| YCS → [Job Scams（EMSCAD）](../../data/job_scams/) | [v7](../../benchmark/Youtube_Collusion_Scam/versions/v7/lfs.py) | 27 | non-scam / scam | 11,318 | 1,424 | 1,430 |
| **合计** | | **168** | | **58,836** | **8,044** | **13,609** |

[IMDb v5 的验收记录](../../benchmark/IMDb/versions/v5/results/decision.json)显示验证集 Q 增量为 0.0048，未达到 0.01 的门槛，所以使用 [v4](../../benchmark/IMDb/bert_summary.md)。各源版本的脚本 SHA-256 均与该版本已有的 `simple_vote/tfidf_lr_results/metrics.json` 输入记录一致。

## 结果解读

- [Yelp → TripAdvisor](Yelp_to_TripAdvisor/report.md) 的多数票覆盖 3,099 / 3,662 条，弱标签 Macro-F1 为 73.38%，下游 LR 达到 80.49%。
- [IMDb → Rotten Tomatoes](IMDb_to_RottenTomatoes/report.md) 仅有 38 / 1,066 条测试文本获得弱标签。849 条目标短评不足 160 字符，多条 IMDb 规则设有 160 至 250 字符的最低长度要求。
- [EDOS A → CMSB](EDOS_to_CMSB/report.md) 的多数票训练弱标签中只有 35 / 1,042 条属于性别歧视，LR 在测试集全部预测为非性别歧视。Snorkel 为该类提供了 483 / 1,049 条训练样本，其 LR 命中 244 条性别歧视样本中的 182 条。
- [YCS → Job Scams](YCS_to_JobScams/report.md) 的 Snorkel 仅给出 442 条非诈骗训练标签，缺少诈骗类，按示例跳过 LR。多数票的 LR 能训练，但漏掉了全部 60 条诈骗样本。该组 95.80% 的准确率对应 0% 的诈骗召回率。

## 离线复现

在仓库根目录运行。实测环境为 Python 3.13.9、NumPy 2.3.3、scikit-learn 1.7.2 和 Snorkel 0.10.0。

```powershell
python -B transfer/forward/run_transfer.py

# 任选单个方向或阶段
python -B transfer/forward/run_transfer.py --direction AGNews_to_HuffPost
python -B transfer/forward/run_transfer.py --only-weak
python -B transfer/forward/run_transfer.py --only-lr --aggregators simple_vote Snorkel
python -B transfer/forward/run_transfer.py --only-report
```

默认重跑会更新六个方向的输出，`--direction` 接受[清单](manifest.json)中的方向名。用 `--sync-source` 可从指定源版本重新同步冻结副本。各方向共享一套代码，每个方向独立保存配置和结果。

本次按示例默认设置未微调 BERT。已用 `--only-bert --bert-args --check-data` 检查可训练的 11 组输入。若需追加训练，可在本地准备好 `bert-base-cased` 后运行 `python -B transfer/forward/run_transfer.py --only-bert --bert-args --device cuda`。

## 评估口径

1. [数据加载](evaluate.py)核对源脚本、验收决策、目标划分哈希、样本数、ID 和类别顺序。训练集只读 `train_unlabeled.csv`，规则只接收原始 `text`。
2. [弱标签聚合](tools/runner.py)使用未加权多数票和 Snorkel LabelModel。两者在平票或全弃权时均弃权。Snorkel 按目标验证集估计类别先验，在训练集投票上拟合 500 轮，种子 42，使用 CPU。全量 Macro-F1 把弃权计作真实类别的漏判。
3. [TF-IDF + LR](tools/train_logistic.py)只在非弃权训练文本上拟合词表与分类器，词级 1–2 gram，次线性词频，最多 100,000 个特征。按目标验证集从 C ∈ {0.1, 1, 10} 中选择，平分取最小值。二分类用 liblinear 和类别 1 的 F1，四分类沿用 [AGNews](../../benchmark/AGnews/tools/train_logistic.py) 的 lbfgs 和 Macro-F1。测试标签只用于计分与诊断。
4. 逐条 LF 诊断沿用示例。训练和测试均未触发记为休眠，测试投票准确率至少 80% 记为有效迁移，低于 60% 记为域偏移失配，其余归为低频或中等迁移。状态描述已观察到的投票表现，解读时应同时看票数。

## 文件说明

每个方向的 `<源>_to_<目标>/` 下保存 `config.json`、`report.md` 和 `summary.json`。下表路径相对于该方向的 `versions/v1/`，其中 `<聚合器>` 为 `simple_vote` 或 `Snorkel`。

| 文件 | 内容 |
| --- | --- |
| `lfs.py` | 与源脚本逐字节相同的冻结副本 |
| `results/` | 原始投票矩阵、逐条 LF 迁移诊断和脚本来源记录 |
| `<聚合器>/` | 弱标签、概率、覆盖率、冲突率、分类指标与报告，Snorkel 另存标签模型 |
| `<聚合器>/tfidf_lr_results/` | 选参记录、分类器、验证与测试预测、指标和报告。缺类时保存跳过原因 |

上一轮的[多数票结果](evaluation/report.md)和[固定 C=1 的 LR 结果](evaluation/downstream/report.md)保留在 `evaluation/` 下，可用 `python -B transfer/forward/evaluation/run.py` 单独复现。当前主实验以[正向迁移汇总](report.md)为准。
