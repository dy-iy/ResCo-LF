# 离线回放与 LR 复现说明

[返回结果页](README.md)

## 实验范围

只读取完整方法的初始规则及前四次尝试中的归档候选。没有调用大模型，没有对候选重新生成或微修，也没有改动原实验文件。每组参数从同一初始脚本开始。缩短迭代预算时使用相应的前缀，拒绝也计作一次尝试。

- 七个基础任务为 SMS、YouTube、IMDb、Yelp、AGNews、EDOS 和 YCS。另有六个扩展任务作为反向迁移的源。十二个迁移方向沿用论文的六组双向配对，不含 SMS 与 YouTube 之间的两个额外方向。
- 默认组合为 T=4、B=5、β=0.25、γ=0.05、ε=0.01。每次改变一个参数，不同曲线共用默认点，共 18 个唯一配置。正确记 +1，弃权记 0，误标记 −1。沿用原来对新增 LF 的命中门槛。
- 先在源域做选择。Q 是各类别净收益的算术均值。用开发集五个分层子集内的 Q 标准差和未标注训练样本的异类投票冲突率，按 S = Q − β × 标准差 − γ × 冲突率重算边际收益。分层种子沿用原记录。早期七任务使用了全体 Q 与子集 Q 均值的平均值，此处统一使用当前公式。默认配置逐轮核对所选规则集、实际 ΔQ 和验收结果。
- [选择程序](selection.py)沿用[原离线回放](../ablations/guard_replay.py)的前向选择、同名互斥、反向剪枝、空选回退和整轮验收。保留已发生的微修候选。如前面的决策已改变规则集，跳过无法应用的同名新增或已不存在的修改与删除。每轮按实际接受的规则集进入下一轮。B 只限制选择数，无上限仍需满足增益和相容性要求。ε 只改变严格门槛 ΔQ > ε，不改变归档微修。不能据此推断重新生成反馈、候选及微修时的表现，也不能估计不同 B 的 API 成本。
- 冻结保留的规则，分别用于本域和目标域。单轮版本与跨域脚本不会使用目标标签来筛选。按简单多数投票打标，零票或最高票并列都弃权。直接投票的全量 Macro-F1 按真实类别计算，弃权造成漏判。
- 每个评估域都只用本域非弃权训练样本和对应硬弱标签。任何类别缺失都跳过本次训练。训练金标不进入拟合。词级 TF-IDF 使用 1–2 gram、100,000 特征上限及次线性词频，每组只在选中的文本上拟合。LR 的二分类求解器为 liblinear，多分类为 lbfgs，随机种子 42，无类别权重，迭代上限 2,000。按开发集二分类正类 F1 或多分类 Macro-F1 从 0.1、1、10 中选 C，并列选较小值。迁移 LR 使用了目标开发集标签。测试集仅用于最终评估。
- 只有同一评估任务中样本顺序一致且整条训练弱标签向量完全相同时，才共享同一次 LR 网格搜索。每个配置仍分别保存测试集投票结果。每条记录的 fit_key 指向本任务实际拟合结果。相同配置同时出现在多条曲线时只拟合一次。
- 所有均值按任务或方向等权、先取均值再四舍五入。每个参数内部固定共同可训练方向，避免分母变化造成误读。另列每档全部可训练方向的均值。未重新抽样或进行多次独立生成。测试结果用于事后分析，未用来选择方法参数。

## 文件索引

| 路径 | 内容 |
|---|---|
| [summary.csv](summary.csv) | 各参数档位汇总。source7 为基础七任务，source12 为配对的十二个源任务，source_paired 与当前参数的共同有效迁移方向逐一对应。common 按该参数全部档位的交集计算，available 按当前档位的有效方向计算。 |
| [transfer_lr.csv](transfer_lr.csv) 和 [source_lr.csv](source_lr.csv) | 每行一个方向或任务，每列一个唯一配置。default 是默认组合，B_uncapped 表示不额外设选择上限。空值表示缺类。 |
| [details.csv](details.csv) | 每个配置、任务或方向的训练类别计数、覆盖率、弱标签和 LR 指标、选定 C、与默认值的差、选入的编辑数等。类别计数按编号从 0 起排列。所有 pct 列为百分数，pp 列为百分点。 |
| [verification.json](verification.json) | 逐任务核验状态、四轮保留的源版本、搜索次数与无法训练的档位。只有全部检查通过才写入。 |
| [reference_endpoints.csv](reference_endpoints.csv) | 四轮 LR 与原始主实验终点对照，后者直接读取旧档，列出尝试次数、版本、指标路径。 |
| [diagnostics](diagnostics/) | 事后诊断，包含逐一排除某个迁移方向后的均值与差值，以及对 SenTube → YouTube 最终脚本增删单条规则的结果。与主回放分开。 |
| [source_votes](source_votes/) 和 [selections](selections/) | 复核选择所用的候选投票列，按代码 SHA-256 索引，先 valid 后 train。每个源任务的 JSON 记录逐轮选择、跳过的编辑及最终规则摘要。 |
| [weak_labels](weak_labels/) | 每个任务的逐样本弱标签 NPZ。按 train_ids 和 test_ids 对齐，数组键为 train_配置名 和 test_配置名。−1 表示弃权。 |
| [results](results/) | 每个任务或方向的 metrics.json 记录训练配置、C 搜索、预测指标和输入摘要。predictions.npz 含验证与测试 ID、真实类别、各独立拟合的预测类别。预测键为 valid_拟合名 和 test_拟合名。原始 JSON 分数尺度为 0–1。 |

[核验程序](verify.py)逐项比对默认设置与归档的训练弱标签、验证和测试预测、选定 C、Macro-F1 及准确率。对各档位重新从逐条预测计算 F1 和准确率，校验共享拟合的训练标签与验证选参，另用历史回放结果核对七组评分权重设置。

## 本地复现

在仓库根目录使用 PowerShell，环境为 Python 3.13.9、NumPy 2.3.3、scikit-learn 1.7.2。各步骤只写本文件夹的实验产物。重跑会刷新对应结果。保留 source_votes 时可直接从第二步开始。

```powershell
$py = 'D:\Miniconda\python.exe'
& $py -B -X utf8 offline_lr_sensitivity/votes.py --workers 8
& $py -B -X utf8 offline_lr_sensitivity/label.py --jobs 3
& $py -B -X utf8 offline_lr_sensitivity/train.py --jobs 2
& $py -B -X utf8 offline_lr_sensitivity/verify.py
& $py -B -X utf8 offline_lr_sensitivity/summarize.py
& $py -B -X utf8 offline_lr_sensitivity/diagnose.py
```

原始训练配置可对照[源域训练器](../benchmark/AGnews/tools/train_logistic.py)和[迁移训练器](../transfer/forward/tools/train_logistic.py)。所有命令都在本地运行，不需要 API 密钥。
