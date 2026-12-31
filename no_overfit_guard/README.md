# 移除抗过拟合机制

[本域四轮结果](domain_summary.md) · [双向迁移](transfer/report.md) · [跨组对照](../ablations/comparison.md) · [训练核验](../ablations/training_audit.md)

本组的 [ResCoConfig](core/workflow.py) 继承完整方法，将 `enable_overfit_guard` 固定为 `False`。其余工作流直接使用 [benchmark 实现](../benchmark/core/workflow.py)。验收记录中的方法名沿用 ResCo-LF，具体实验开关保存在每轮 `results/decision.json` 的 `config` 中。

## 唯一的配置差异

| [编译器](../benchmark/core/compiler.py) | 完整方法 | 本组 |
|---|---|---|
| 新增 LF 的训练命中门槛和命中率检查 | 启用 | 关闭 |
| 开发集五折 Q 标准差惩罚 | 0.25 × 标准差 | 关闭 |
| 无标注训练集冲突惩罚 | 0.05 × 冲突率 | 关闭 |
| 候选集合评分 | Q 减去两项惩罚 | Q |

仍计算训练命中数和冲突率用于诊断。评分器跳过分折计算时将 `fold_std` 写为 0，不能据此判断各折完全一致。残差反馈中的慎用词提示、语法和安全检查、双专家、动态贪心、反向剪枝、按需微修均保留。四轮均按源开发集多数票的类别均衡净收益验收，只有 ΔQ 严格大于 0.01 才更新脚本。

## 复现

从仓库根目录执行。首条只对未满四轮的任务调用模型，已有归档会跳过。完整模型配置和数据使用范围见[实验说明](../ablations/README.md)。

```powershell
D:\Miniconda\python.exe -B -X utf8 ablations/iterate.py --arm no_overfit_guard --jobs 3
D:\Miniconda\python.exe -B -X utf8 ablations/domain.py --arm no_overfit_guard
D:\Miniconda\python.exe -B -X utf8 no_overfit_guard/transfer/run.py --jobs 4
```

单任务入口 `run.py --dataset SMS --version v1 --iterations 4` 与其它消融的单任务命令一致。这里的轮数表示追加尝试，适合在只有 v1 的新实验副本中使用。对现有归档优先使用上面的批量入口。
