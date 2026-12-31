# 每轮编辑上限 B 的敏感性实验

[结果分析与附录文字](结果分析.md) · [绘图脚本](plot.py) · [各档均值](summary.csv) · [逐任务指标](by_case.csv) · [逐轮核验](rounds.csv)

## 实验设计

每个配置按 7 个域内任务和 10 个迁移方向分别取等权平均。域内任务包括 SMS、YouTube、IMDb、Yelp、AGNews、EDOS A 和 YCS。双向迁移包括 YouTube ↔ SenTube、IMDb ↔ Rotten Tomatoes、Yelp ↔ TripAdvisor、AGNews ↔ HuffPost、EDOS A ↔ CMSB。每个配置需要在 12 个不同的源数据集上取到规则集。域内与迁移共用同一源任务的保留版本。

| B | 规则来源 | 评估方式 |
|---:|---|---|
| 1、3、7、9 | 在 B1、B3、B7、B9 中分别进行四次迭代尝试 | 按验收链选择最终规则，在本地用 Simple Vote + TF-IDF + LR 评估 |
| 5 | 复用前四轮归档及对应预测 | 只读核对与 β、γ 默认组的 17 项指标，不重新迭代、生成候选或拟合 |

每个新分支共享同任务的初始规则和首轮专家候选。各自重新评分、选择子集和验收。若满足原始微修条件，首轮也可以请求微修。第 2 至第 4 轮使用该分支的当前规则和拒绝记录构造反馈，独立调用 deepseek-v4-pro。每次尝试均计入四轮预算，连续拒绝上限统一设为 4。原归档各任务也都完成了四次尝试。仅在开发集净收益增量严格大于 0.01 时接受修改。

固定 β = 0.25、γ = 0.05，B 只控制编译器最多选择的编辑数以及相应的脚本检查。保持原生成预算，每轮最多新增 5 个候选目标、修正 3 个已有目标。同一目标最多选一次，微修沿用已有目标。由此，B = 9 表示选择不再受额外上限约束，理论上每轮最多能同时保留 8 项独立修改。结果需结合实际编辑数和触顶频率解释。

测试集仅用于本地评估。优化和验收仅使用源域训练及开发信息。迁移时冻结源域规则，分别在各目标训练集的非弃权样本上拟合 LR，用当地开发集选择 C。若某类训练弱标签缺失，记录缺类状态，对应指标留空。各档完整可训练时报告固定的 7 项和 10 个方向均值，出现缺类时同时列出跨档共同可训练集合的均值及其样本数。

每个参数和任务组合只有一条轨迹，模型生成也会带来差异。部分 B = 5 历史评分基项使用完整开发集净收益与子集均值的平均值。只读对照[使用当前评分公式的既有回放记录](../offline_lr_sensitivity/selections/)后，12 个源数据集共 48 次尝试的入选候选集合、开发集净收益增量及验收决定均与原归档一致。B = 5 的分数仍直接取自原始四轮结果。

## 文件与执行顺序

从仓库根目录运行。前两条命令分别核对初始条件、在本地执行共享首轮。第二条可选，已禁用模型调用，遇到微修会在验收前暂停。第三条命令联网续跑至四轮，读取本地已完成的验收记录，遇到暂停的首轮会重新编译并执行微修。仅在获准发送源规则、训练和开发样本反馈及支付模型调用费用后运行第三条命令。已完成的分支会跳过。

```powershell
& 'D:\Miniconda\python.exe' -B -X utf8 changeB/run.py --prepare
& 'D:\Miniconda\python.exe' -B -X utf8 changeB/run.py --local-first --jobs 12 --workers 6
& 'D:\Miniconda\python.exe' -B -X utf8 changeB/run.py --budgets 1 3 7 9 --jobs 16 --workers 7
```

以下步骤只在本地运行。第一条可在迭代过程中并行启动，按保留版本训练及核验 LR。所有轨迹均完成后，可去掉 `--watch 15` 一次性评估剩余任务。已有全部分数时，可改用第二条只读预测、重新汇总。第三条核验逐轮编辑和调用记录，第四条在所有分数完整时绘图。

```powershell
& 'D:\Miniconda\python.exe' -B -X utf8 changeB/evaluate.py --watch 15 --jobs 2 --vote-jobs 8 --strict
& 'D:\Miniconda\python.exe' -B -X utf8 changeB/evaluate.py --only-report --strict
& 'D:\Miniconda\python.exe' -B -X utf8 changeB/audit.py
& 'D:\Miniconda\python.exe' -B -X utf8 changeB/plot.py
```

也可在评估进程运行时单独执行 `changeB/evaluate.py --prepare-transfers --vote-jobs 6`，预先计算尚未开始的迁移方向，优先处理较大的目标集。并行计算保留行顺序，每个划分的前后各 16 条投票用串行流程复核，核对通过后再发布完整目录。最终表格仍由评估进程写入。

汇总表只展示已完成全部 17 项评估的配置。逐任务表以 B、评估类型、任务名标识结果。核验程序在完成后生成 rounds.csv 和 audit.json，区分新增调用和归档用量。顶层 all_recorded_calls 和 all_recorded_tokens 包含本次已记录的中断调用，排除默认组历史用量。绘图文件为 edit_budget.pdf、edit_budget.svg 和 edit_budget.png。
