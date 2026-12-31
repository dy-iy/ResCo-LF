# β、γ 联合敏感性实验（7 项域内任务、10 个迁移方向）

[结果分析](结果分析.md) · [九组均值](grid.csv) · [逐项指标](by_case.csv) · [补充实验逐轮记录](rounds.csv) · [补充实验核验](audit.json)

## 评估范围

每组参数对 SMS、YouTube、IMDb、Yelp、AGNews、EDOS A 和 YCS 的测试集 Macro-F1 取等权平均。迁移均值沿用[原实验](../README.md)的五组双向配对，共十个方向。SMS 和 YCS 只计入域内评估。每项均采用简单多数投票和 TF-IDF + LR，依据对应开发集选择正则化参数。

每个任务均采用前四次尝试后保留的规则集。更新被拒绝时保留父版本，拒绝也占用一次尝试。默认组合 β = 0.25、γ = 0.05 沿用原始四轮结果。另八组组合在 SMS 和 YCS 上各运行一次，初始规则和首轮专家候选与该任务的默认组相同。各分支独立评分和验收，自第二轮开始根据自身反馈调用模型。首轮选择与固定候选回放核对，后续评估使用实际生成的规则。

## 核验与复现

在仓库根目录使用原实验环境执行。以下两条命令不调用大模型。第一条读取已完成的 SMS 和 YCS 分支，核对四轮决策、调用记录及训练输入，仅在缺少 LR 时进行本地拟合。添加 `--only-check` 可只读检查。第二条检查每组七项域内及十项迁移结果，从逐条测试预测复算 Macro-F1 和准确率，刷新本目录下的表格和上层目录的热力图。参见[绘图脚本](../plot.py)和[原十项域内汇总](../grid.csv)。

```powershell
& 'D:\Miniconda\python.exe' -B -X utf8 beta_gamma_analyze/base7/complete.py
$chartPython = Join-Path $HOME '.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
& $chartPython -B -X utf8 beta_gamma_analyze/base7/summarize.py
```

单独重绘时运行 `& $chartPython -B -X utf8 beta_gamma_analyze/plot.py`。绘图沿用 [A_blue 原版脚本](../heatmap_styles/draw.py)，需要 ReportLab、pypdf 和 Poppler。左侧色标为 84–88，右侧色标为 60–72。

以下命令仅供重建两项首轮校验文件、续跑缺失轨迹。第二条会将训练和开发样例、规则与反馈发送到项目配置的 DeepSeek 服务并产生调用费用。已有完整保留记录的分支会跳过。

```powershell
& 'D:\Miniconda\python.exe' -B -X utf8 -c "from beta_gamma_heatmap.grid import select_grid; select_grid('SMS'); select_grid('Youtube_Collusion_Scam')"
& 'D:\Miniconda\python.exe' -B -X utf8 beta_gamma_analyze/run.py --datasets SMS Youtube_Collusion_Scam --jobs 16 --workers 0
```
