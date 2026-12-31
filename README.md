# ResCo-LF

ResCo-LF 用 Python 标注函数（LF）为无标签文本生成分类标签。两个智能体分工优化规则，一个补充遗漏的情形，另一个修正导致误标或投票冲突的规则。系统在开发集上评估修改组合，只接受能提升标注质量的更新。

规则确定后，即可在本地标注同一任务的新文本，无需再调用大模型。

## 离线复现 SMS 垃圾短信分类

仓库已包含数据和 [v8 标注函数](benchmark/SMS/versions/v8/lfs.py)。在仓库根目录运行以下命令，无需 API 密钥。重新评估和训练会更新对应版本的结果文件。

```bash
python -m pip install "langgraph==1.1.10" "snorkel==0.10.0" "scikit-learn==1.7.2" numpy joblib openai httpx python-dotenv

# 用已有规则生成多数投票和 Snorkel 两套弱标签
python benchmark/run.py --dataset SMS --version v8 --iterations 0

# 用多数投票标注的训练样本拟合 TF-IDF + 逻辑回归
python benchmark/SMS/tools/train_logistic.py --version v8 --aggregator simple_vote
```

4,571 条训练短信中，有 3,857 条通过多数投票获得标签。用这些样本训练的逻辑回归在 500 条测试短信上的 **Macro-F1 为 96.37%，准确率为 98.40%**。

[规则迭代报告](benchmark/SMS/report.md) · [逐条弱标签](benchmark/SMS/versions/v8/simple_vote/weak_labels.csv) · [逻辑回归报告](benchmark/SMS/versions/v8/simple_vote/tfidf_lr_results/report.md) · [BERT 结果](benchmark/SMS/bert_summary.md)

## 用大模型迭代规则

参照 [.env.example](.env.example) 在仓库根目录配置 `.env`，填写 DeepSeek API 密钥和模型名。以下命令从 `v1` 开始，最多迭代 4 轮，每轮最多保留 5 项修改。运行会产生 API 费用。

```bash
python benchmark/run.py --dataset SMS --version v1 --iterations 4 --max-lf-changes 5
```

## 论文结果

主实验统一采用[四轮尝试](ablations/README.md)。七个任务的弱标签 Macro-F1 从 28.78% 升至 67.68%。在有小样本记录的五个任务上，每项使用 50 条金标时，直接监督、初始规则和四轮规则训练的逻辑回归分别达到 73.22%、81.73% 和 89.66%。

下表为各任务延长至 4–9 轮后的结果，沿用原始训练配置。七个任务等权平均，先取均值再四舍五入。

| 弱标签聚合 | 下游分类器 | Macro-F1 | 准确率 |
| --- | --- | ---: | ---: |
| 多数投票 | TF-IDF + 逻辑回归 | 87.41% | **90.08%** |
| 多数投票 | BERT | **88.51%** | 89.78% |
| Snorkel | TF-IDF + 逻辑回归 | 85.55% | 86.57% |
| Snorkel | BERT | 86.36% | 86.88% |

## 其他实验

[四组消融与统一四轮对照](ablations/README.md)涵盖 13 个源任务、7 组双向迁移。[逐方向结果](ablations/comparison.md)与[源任务核验](ablations/training_audit.md)使用相同的前四轮验收口径。

| 实验 | 代码与结果 |
| --- | --- |
| 消融与对照 | [移除过拟合保护](no_overfit_guard/README.md) · [合并两个智能体](joint_agent/README.md) · [移除残差引导](no_residual/README.md) · [移除集合级选择](no_set_level_selection/README.md) |
| 敏感性分析 | [集合评分权重](beta_gamma_analyze/base7/README.md) · [编辑上限](changeB/README.md) · [验收门槛](offline_lr_sensitivity/acceptance_threshold/README.md) |
| 开发集规模 | [50 条](dev50/README.md) · [100 条](dev100/README.md) · [200 条](dev200/README.md) |
| 鲁棒性与迁移 | [输入扰动](robustness/robustness_summary.md) · [SMS → YouTube](SMS_to_YouTube/README.md) · [YouTube → SMS](YouTube_to_SMS/README.md) |
| [六组双向迁移](transfer/README.md) | [正向](transfer/forward/report.md) · [反向](transfer/reverse/report.md) · [与目标本域结果对照](transfer/comparison.md) |
