# β 与 γ 的联合敏感性实验

**论文热力图采用七项域内任务和十个迁移方向。** 补齐 SMS 和 YCS 后，默认配置的域内均值为 87.47%，迁移均值为 71.15%。见 [热力图绘制脚本](plot.py)、[七任务结果分析](base7/结果分析.md)、[九组均值](base7/grid.csv)、[逐项指标](base7/by_case.csv) 和 [补跑及核验说明](base7/README.md)。

## 原十项配对实验

下文描述原来的十项配对实验，其默认配置的域内均值为 79.97%，迁移均值为 71.15%。[原结果分析](结果分析.md)、[原版汇总数据](grid.csv)、[逐任务结果](by_case.csv) 和 [核验记录](audit.json) 均予保留。

每个参数组合运行一次。横向比较采用统一的四轮预算，默认组为 β = 0.25、γ = 0.05。其他 8 组按 `β_γ` 命名，各组目录下的每个数据集有独立的迭代轨迹和模型调用记录。默认组只读，入口见下文。

## 如何查找结果

| 文件 | 内容 |
| --- | --- |
| `grid.csv` | 每个完整组合的域内和迁移平均 Macro-F1（%），及相对默认值的变化（百分点） |
| `by_case.csv` | 每项任务的测试分数、验证集选定的 C、实际训练量、源版本及可追溯的指标路径 |
| `<β_γ>/scores.csv` | 该组 10 项域内与 10 项迁移结果，路径相对于组目录 |
| `rounds.csv`、`audit.json` | 每轮验收、调用、用量、候选及反馈指纹与核查汇总 |
| `<β_γ>/<源数据集>/retained.json` | 验收后实际保留的版本。若最后一轮拒绝，保留此前通过的版本 |
| `<β_γ>/<源数据集>/versions/vN/results/` | 本轮残差证据、模型回复、候选、编译报告与验收决策 |
| `<β_γ>/<源数据集>/versions/vN/simple_vote/tfidf_lr_results/` | 本域下游 LR 训练、验证集选参和测试预测 |
| `<β_γ>/transfer/<forward 或 reverse>/<方向>/versions/v1/` | 冻结的保留规则、迁移弱标签与下游 LR |

## 实验口径

每一对数据集都双向迁移。范围限定为 YouTube ↔ SenTube、IMDb ↔ Rotten Tomatoes、Yelp ↔ TripAdvisor、AGNews ↔ HuffPost、EDOS A ↔ CMSB。各域内任务与各迁移方向分别等权平均，先计算每个任务所有类别的 Macro-F1，再对 10 项任务取均值。所有结果均由 simple_vote 生成的非弃权训练弱标签拟合 TF-IDF + LR。二分类按验证集正类 F1、多分类按验证集 Macro-F1，从 0.1、1、10 中选 C。测试结果不参与规则筛选和超参数选取。

1. 初始规则为原任务的 v1。首轮复用同一任务归档的 v2 专家原始候选池，逐组独立重算残差、执行编译、打分、筛选和验收。10 个共享池均未触发首轮微修复。首轮归档回复和来源保存在 v2/results，首轮模型用量不计入本次新增消耗。
2. 第二至第四轮对应 v3 至 v5。每个分支根据自己的保留版本和拒绝记录，使用原工作流重建反馈，独立调用 deepseek-v4-pro。保留原始的专家触发条件、并发、错误修复和微修复逻辑。即使反馈相同，各分支仍单独发出请求。
3. 直接使用 `benchmark/core/workflow.py` 的 LangGraph 和两套基准的原始工具。每轮将该分支的 β 和 γ 传给原 StabilityScorer，包含原子打分、子集选择、剪枝和微修复后的重新编译。评分为 Q − β × 五折 Q 标准差 − γ × 训练集冲突率。验收仍要求验证集 ΔQ 严格大于 0.01。单轮最多改动 5 个 LF，反馈种子从 42 加当前轮数，连续拒绝阈值在原始集为 3、扩展集为 4。其他开关按各任务原始配置加载。
4. 原始集使用 `benchmark/<任务>`，扩展集使用 `more_data_benchmark/<任务>`。默认组读取各源任务 v2 到 v5 的决策链与对应的保留版 LR，迁移取 `ablations/full_transfer/` 中匹配的四轮结果。该口径不混入后续追加迭代。早期 5 个原始任务归档以 (Q + 五折均值) / 2 作为惩罚前基项，现行代码基项为 Q。核验脚本对照现公式的默认回放记录检查 40 轮入选候选集合与验收决策。归档默认组和新组生成时间不同，单次实验也包含模型采样波动。
5. 并行加速仅用于计算和调度。对固定数据划分、共享头和函数 AST 完全相同的独立 LF，可复用其确定性投票。v1 和首轮合并代码相同的 v2 可复用该数据集同版本的确定性评价。第 2 至 4 轮不共享模型回复或候选池。Snorkel 拟合在进程内串行，避免全局随机种子互相影响。

## 复核与续跑

在仓库根目录执行以下命令。第一条只对缺失保留记录的分支继续迭代，可能产生模型费用。完整组无需重新生成。第二条只训练缺少的 LR，也可添加 `--watch 15` 跟随进行中的迭代。最后两条根据原十项配对实验重新生成汇总和核验表。七任务论文图的复现命令见[补跑及核验说明](base7/README.md)。

```powershell
& 'D:\Miniconda\python.exe' -B -X utf8 beta_gamma_analyze/run.py --jobs 16 --workers 5
& 'D:\Miniconda\python.exe' -B -X utf8 beta_gamma_analyze/live_lr.py --jobs 1 --vote-jobs 4 --strict
& 'D:\Miniconda\python.exe' -B -X utf8 beta_gamma_analyze/live_lr.py --only-report --strict
& 'D:\Miniconda\python.exe' -B -X utf8 beta_gamma_analyze/audit.py
```

本次将 YouTube 与 CMSB 先行并发启动，其余 8 个任务在另一进程并发执行。另有两个可选的本地加速命令，可以和上面的 LR 监听程序并发运行。两者均使用原始训练器或投票器，先写入独立的临时目录，通过检查后再交给主进程。迁移投票工作进程可保留更多已编译的正则表达式，以减少重复编译。LR 监听程序最终检查脚本、数据划分、输入哈希与训练量。

```powershell
& 'D:\Miniconda\python.exe' -B -X utf8 beta_gamma_analyze/transfer_queue.py --jobs 5 --watch 15
& 'D:\Miniconda\python.exe' -B -X utf8 beta_gamma_analyze/domain_queue.py --watch 45
```

依赖仓库已有的冻结数据、两套基准、迁移训练器和 `beta_gamma_heatmap/traces`。旧的离线回放记录只用于首轮一致性与历史默认组检查，不提供新分支的下游分数。
