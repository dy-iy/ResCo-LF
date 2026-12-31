# 四组消融与双向迁移

[跨组对照](comparison.md) · [抗过拟合机制与迁移分析](guard_analysis.md) · [训练核验](training_audit.md) · [逐方向指标 CSV](scores.csv) · [配对差值 JSON](comparison.json)

## 本次结果

去掉抗过拟合机制后，多数票迁移的全量 Macro-F1 从 31.37% 升至 40.61%，14 个方向中 13 个上升，只有 YCS → Job Scams 下降。覆盖率从 30.21% 升至 40.01%，已覆盖准确率从 76.34% 升至 79.62%。即使排除 YouTube 作为源任务的两个方向，剩下 12 个方向的平均增幅仍为 5.84 个百分点。

多数票产生的弱标签用于训练目标域 LR 时，移除抗过拟合组和完整方法在 13 个共同方向上分别为 66.93% 和 66.49%，6 胜、1 平、6 负。移除集合级选择后，弱标 F1 只下降 0.18 个百分点，下游 LR 下降 7.40 个百分点。评价规则时需要分别看直接打标和下游训练结果。

四组消融共完成 56 个方向、112 组聚合评估。105 组完成 LR 训练，7 组因训练弱标签缺少类别而跳过 LR。单类预测仍按实际分数统计。每个源任务在每组只运行一次，候选内容与保留数量也有变化，这批数据不能把差异单独归因于某一项惩罚。

[固定候选的交叉回放](guard_analysis.md)显示，沿用完整组和移除组各自的四轮提案，仅关闭筛选保护时，多数票迁移 F1 分别提高 0.14 和 0.39 个百分点。回放保留已有的后续候选，不能衡量重新生成的间接效应。[YouTube → SMS](youtube_sms.md) 和 [CMSB → EDOS](cmsb_edos.md) 两项分析用原始测试投票复算个别规则对迁移结果的影响。

## 实验目录

| 实验 | 变化 | 本域结果 | 迁移结果 |
|---|---|---|---|
| 完整方法 | 按源开发集的前四次尝试重新定位保留脚本 | [原始任务](../benchmark/) 和 [新增任务](../more_data_benchmark/) | [14 个方向](full_transfer/report.md) |
| [no_residual](../no_residual/) | 按类随机取样，关闭覆盖残差聚类、词项评分与警示词 | [13 个任务](../no_residual/domain_summary.md) | [14 个方向](../no_residual/transfer/report.md) |
| [no_set_level_selection](../no_set_level_selection/) | 按候选独立增益一次排序，不动态重算或后剪枝 | [13 个任务](../no_set_level_selection/domain_summary.md) | [14 个方向](../no_set_level_selection/transfer/report.md) |
| [joint_agent](../joint_agent/) | 一个智能体同时提出新增、修改、删除候选 | [13 个任务](../joint_agent/domain_summary.md) | [14 个方向](../joint_agent/transfer/report.md) |
| [no_overfit_guard](../no_overfit_guard/) | 取消新增规则命中门槛、分折波动与训练冲突惩罚 | [13 个任务](../no_overfit_guard/domain_summary.md) | [14 个方向](../no_overfit_guard/transfer/report.md) |

## 训练预算和选版

原三组在七个原任务上已有 21 份完整实验，沿用四次尝试的记录。新实验补齐三组各六个新增任务和移除抗过拟合组的全部 13 个任务。CHECKED 已排除。旧实验连续三次拒绝可提前停止，实际均完成四次。补跑沿用新增任务的四次拒绝上限，保证四次候选都能评估。各组同一源任务共享 v1、固定划分、初始反馈种子 42 和每轮最多五项编辑的预算。生成路径、实际调用次数和 Token 消耗可不同。

从 v1 开始按顺序核对 v2–v5 的验收决定。以开发集多数票的类别均衡净收益 Q 计分，正确、弃权、错误分别记 +1、0、−1。只有 ΔQ > 0.01 才替换当前脚本。拒绝时沿用父版本，不能把第 4 次候选直接当成最终脚本。完整方法也统一按这一规则选择，原仓库延长迭代的最终版分数可能不同。

## 七组双向迁移

SMS ↔ YouTube、YouTube ↔ SenTube、IMDb ↔ Rotten Tomatoes、Yelp ↔ TripAdvisor、AGNews ↔ HuffPost、EDOS ↔ CMSB、YCS ↔ Job Scams。每对按左到右记正向，右到左记反向。YouTube 对两个目标使用同一份冻结脚本。迁移目录里的 `versions/v1/lfs.py` 是冻结副本，真实源版本记录在方向目录的 `config.json`。

沿用 [transfer 协议](../transfer/forward/README.md)。同一投票矩阵分别用于多数票和 Snorkel。前者直接应用规则，后者在目标训练投票上拟合 500 轮，类别先验来自目标验证集。下游 TF-IDF + LR 在获得弱标签的目标训练文本上拟合，验证集从 0.1、1、10 中选 C。二分类按类别 1 的 F1 选参，四分类按 Macro-F1 选参。原始目标训练金标不参与拟合。仅多数票直接迁移不需要目标标签。

## 从仓库根目录运行

批量训练会跳过已有四次验收的源任务。配置沿用根目录 `.env`。缺失轮次会对外调用 DeepSeek 并产生费用，发送内容包括源训练和开发样例、诊断信息和规则代码。测试文本只在本地用于评估。源数据沿用 [固定清单](../more_data_benchmark/tasks.json)，新增数据的标签翻译在临时目录中进行。

```powershell
foreach ($arm in 'no_residual','no_set_level_selection','joint_agent','no_overfit_guard') {
    D:\Miniconda\python.exe -B -X utf8 ablations/iterate.py --arm $arm --jobs 3
}
D:\Miniconda\python.exe -B -X utf8 ablations/domain.py --jobs 2
D:\Miniconda\python.exe -B -X utf8 ablations/transfer.py --jobs 4
```

下列命令只检查归档和刷新报告，不产生模型请求。训练核验检查输入、响应记录和源开发集验收。迁移核验检查源文件与冻结副本、聚合及下游输入哈希。跨组汇总从投票矩阵复算测试多数票，并对照原始目标测试标签复算两类弱标签及下游 F1。

```powershell
D:\Miniconda\python.exe -B -X utf8 ablations/audit_training.py
D:\Miniconda\python.exe -B -X utf8 ablations/domain.py --only-report
D:\Miniconda\python.exe -B -X utf8 ablations/transfer.py --only-report
D:\Miniconda\python.exe -B -X utf8 ablations/compare.py
```
