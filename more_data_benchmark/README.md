# 六个新增数据集的规则迭代与反向迁移

[本域四轮记录](report.md) · [反向迁移结果](../transfer/reverse/report.md) · [双向迁移对照](../transfer/comparison.md) · [任务清单](tasks.json)

## 本次结果

六组各完成四轮，接受 22 个候选，拒绝 2 个。Rotten Tomatoes 使用 v4，其余使用 v5。DeepSeek 的 `deepseek-v4-pro` 共返回 51 次，包括两个专家各 24 次及 3 次微修，合计 747,974 Token。每轮的验收记录和响应摘要见 [summary.json](summary.json)。

下表是六个任务等权的测试集全量 Macro-F1。本域前两列评估新增数据，右侧两组比较反向迁移和旧域本地规则，斜线前为迁移，斜线后为同一目标的本域结果。

| 聚合 | 新域 v1 | 新域保留版 | 反向弱标签 / 旧域本地 | 反向 LR / 旧域本地 |
| --- | ---: | ---: | ---: | ---: |
| 多数票 | 25.22% | 57.38% | 38.70% / 70.32% | 69.93% / 85.92% |
| Snorkel | 22.65% | 53.29% | 38.26% / 68.70% | 67.77% / 84.00% |

[TripAdvisor → Yelp](../transfer/reverse/TripAdvisor_to_Yelp/report.md) 的两套 LR 分别达到 91.47% 和 91.77%，均高于对应本域结果。两套 [Job Scams → YCS](../transfer/reverse/JobScams_to_YCS/report.md) 的 LR 都只预测非诈骗，漏掉 284 条诈骗样本。[CMSB → EDOS A](../transfer/reverse/CMSB_to_EDOS/report.md) 的 Snorkel 训练弱标签里只有 11 条正类，LR 在测试集上全部预测为非性别歧视。

## 数据与起点

每个任务从独立手写的 v1 开始，初始规则只使用正文，命中时返回类别编号，否则返回 `-1`。下表给出 40 条起始规则的主要依据。旧域规则只用于读取既有正向结果和本域对照。

| 新域初始规则 | 数量 | 初始判断依据 | 反向目标 | 目标本域版 |
| --- | ---: | --- | --- | --- |
| [SenTube](sentube_en/versions/v1/lfs.py) | 6 | 赠品、引流、频道推广、评测反馈和产品问题 | YouTube | v5 |
| [Rotten Tomatoes](rotten_tomatoes/versions/v1/lfs.py) | 6 | 短影评的赞赏、观影建议、批评和失望表达 | IMDb | v4 |
| [TripAdvisor](tripadvisor/versions/v1/lfs.py) | 6 | 住宿评价、员工服务、客房状况和再访意愿 | Yelp | v7 |
| [HuffPost](huffpost_4/versions/v1/lfs.py) | 8 | 外交与冲突、体育赛事、商业金融、科技研究 | AGNews | v7 |
| [CMSB](cmsb_en/versions/v1/lfs.py) | 8 | 排斥、性别刻板印象、平权、赞赏和普通交流 | EDOS A | v10 |
| [Job Scams](job_scams/versions/v1/lfs.py) | 6 | 收入诱导、收费话术、经验要求、技术栈和岗位职责 | YCS | v7 |

[datasets.py](datasets.py) 根据清单核对原 CSV、类别和 v1 的 SHA-256。固定划分不变，训练只读 `train_unlabeled.csv`。临时目录中按原框架需要映射文件名和验证、测试标签，退出时自动清理。各任务的 `split.json` 同时记录原始文件和映射后的摘要。SenTube 本地划分为 11,317 / 1,602 / 3,206，合计 16,125，沿用已有文件。

## 四轮如何验收

[run.py](run.py) 调用原 [LangGraph 工作流](../benchmark/core/workflow.py)。各任务工具包从 [benchmark 的共享实现](../benchmark/AGnews/tools/) 加载评估、投票、决策和差异分析代码，类别和描述由本任务定义。两个专家根据训练与验证残差提出新增或修改建议，编译器筛选候选并在必要时发起微修。每轮最多改 5 条，反馈种子从 42 开始。

v1 是基线，v2 至 v5 是四次候选。每轮用验证集多数票计算 Q，即先对每个真实类计算（正确数 − 错误数）/ 该类总数，再等权平均。弃权贡献为 0。仅当 ΔQ 严格大于 0.01 时接受。拒绝仍占一次尝试，下一轮继承最后接受版。连续拒绝的提前停止阈值设为 4，以保证完整四轮。测试指标只供报告。

每个任务的 `retained.json` 给出保留版，`tokens.csv` 记录各阶段用量。`versions/v*/results/` 保存投票、单条规则质量、候选轮的蒸馏证据、模型响应、编译报告和验收决策。两种聚合器共用投票，分别保存弱标签和指标。保留版另有 `tfidf_lr_results/`，包括模型、验证和测试预测及选参记录。

## 反向迁移口径

[反向迁移脚本](../transfer/reverse/run_transfer.py) 沿用 [YouTube_to_SMS](../YouTube_to_SMS/) 和 [正向实验](../transfer/forward/) 的处理方式。每个方向的 `transfer/reverse/<方向>/versions/v1/lfs.py` 是**新域保留版的逐字节副本**。这里的 v1 是迁移版本号。首次运行复制，之后核对摘要。反向阶段没有模型 API 请求，也没有针对旧域改写规则。

- [reverse_data.py](../transfer/reverse/reverse_data.py) 按目标类别顺序核对标签、ID、条数和数据哈希。YCS 的验证文件是 `validation.csv`，训练仅保留 ID 和正文。六组均不使用训练金标。
- 多数票忽略弃权，平票和全弃权都不输出。Snorkel 在目标训练投票上拟合 500 轮，随机种子 42，类别先验来自目标验证集。两者均用全量测试集计算 Macro-F1，弃权作为真实类别的漏判。
- TF-IDF + LR 仅用非弃权的训练硬弱标签。词级 1–2 gram，最多 100,000 项，按目标验证集选择 C（0.1、1、10）。二分类按类别 1 的 F1，四分类按 Macro-F1。训练缺类时记录跳过，测试单类预测保留实际分数。验证标签用于先验或选参，因此下游实验有目标域验证监督。
- 双向报告把同一目标、同一划分上的迁移结果与本域保留版配对。方向均值等权，缺少 LR 的配对排除出该项均值。旧域和新域的测试集不同，不能用跨方向分数差直接判断哪套源规则更好。

## 运行

在仓库根目录、项目 Python 环境下运行。此次使用 Python 3.13.9、NumPy 2.3.3、scikit-learn 1.7.2、Snorkel 0.10.0、PyTorch 2.9.1、LangGraph 1.1.10、OpenAI SDK 2.37.0。

```powershell
python -B -X utf8 more_data_benchmark/run.py --iterations 4 --jobs 6
python -B -X utf8 more_data_benchmark/reports.py
python -B -X utf8 more_data_benchmark/train_logistic.py
python -B -X utf8 transfer/reverse/run_transfer.py --jobs 8
python -B -X utf8 transfer/compare.py
python -B -X utf8 more_data_benchmark/verify.py --all-versions
```

只有第一条命令在轮数不足时会调用项目配置的 DeepSeek，发送规则、无标签训练样本片段、带标签验证样本片段并产生费用。测试样本不发送。一次迭代可包含多个专家、修复和微修请求。`--iterations 4` 指历史尝试总数，已完成的任务会跳过。`--dataset cmsb_en` 可选单个任务，也可用该任务的 `orchestrator.py`。汇总脚本针对本次六任务各四轮设计。

复核已有结果只需最后一条命令。它从逐行投票重算多数票，重载 Snorkel 和 LR 模型，对照原始 ID、正文、概率、类别顺序、预测、哈希与指标。需要重新生成表格时运行 [transfer/compare.py](../transfer/compare.py)，会同时刷新本域和反向报告。反向单独重跑支持 `--dataset`、`--only-lr` 和 `--only-report`。本次反向按各任务四轮验收的完成时间分两批启动。大数据集用 8 个进程按顺序分块投票，每个划分抽查首尾各 16 条与原执行器的结果。使用 `--jobs 1` 可让所有投票以原执行器串行运行。
