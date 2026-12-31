# 六组数据集的双向迁移

[双向对照表](comparison.md) · [完整指标](comparison.json) · [正向结果](forward/report.md) · [反向结果](reverse/report.md)

| 方向 | 标注函数来源 | 运行入口 | 输出目录 |
| --- | --- | --- | --- |
| 正向 | [benchmark](../benchmark/) 的保留版 | [forward/run_transfer.py](forward/run_transfer.py) | [forward/](forward/) |
| 反向 | [more_data_benchmark](../more_data_benchmark/) 的保留版 | [reverse/run_transfer.py](reverse/run_transfer.py) | [reverse/](reverse/) |

每个方向的子目录按「源数据集_to_目标数据集」命名。`versions/v1/lfs.py` 保存原样迁移的规则，`config.json` 记录其来源和版本。正向和反向共用 [forward/tools](forward/tools/) 中的投票、聚合和下游训练代码。

## 从已有结果更新报告

在仓库根目录运行以下命令。第一条刷新正向报告，第二条核对六组配对，刷新新增数据集的本域报告、反向报告和双向对照表。两条命令都不重新训练模型。

```powershell
python -B -X utf8 transfer/forward/run_transfer.py --only-report
python -B -X utf8 transfer/compare.py
```

## 重新运行迁移实验

以下命令会更新相应方向的实验结果。正向可用 `--direction YouTube_to_SenTube` 选择单个方向，反向可用 `--dataset sentube_en` 选择源数据集。

```powershell
python -B -X utf8 transfer/forward/run_transfer.py
python -B -X utf8 transfer/reverse/run_transfer.py --jobs 8
python -B -X utf8 transfer/compare.py
```

数据划分、规则版本和评估方法详见[正向实验说明](forward/README.md)与[反向实验说明](../more_data_benchmark/README.md#反向迁移口径)。
