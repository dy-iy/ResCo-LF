# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 14923 | 1641 |
| LF 覆盖 | 35852 → 40509 | 4170 → 4826 |
| LF 新增 / 丢失覆盖 | 5926 / 1269 | 790 / 134 |
| 聚合输出 | 35852 → 40509 | 4170 → 4826 |
| 新增 / 丢失输出 | 5926 / 1269 | 790 / 134 |
| 预测变化样本 | 8266 | 1024 |
| 类别翻转 | 1071 | 100 |
| 投票未变但聚合预测变化 | 85 | 10 |
| LF 冲突 | 1536 → 1655 | 159 → 162 |
| 概率变化样本 | 41778 | 4960 |
| 最大概率差的均值 | 0.071818 | 0.069613 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.62% | 36.36% |
| 全量 Macro-F1 | 45.23% | 51.85% |

验证集：修复 795 · 退化 106 · 新增误标 88


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_technology_science | 211 | 38 |
| lf_business_corporate_action | 3684 | 376 |
| lf_sports_scoreline_hint | 1775 | 340 |
| lf_scitech_gadget_hardware | 3461 | 393 |
| lf_biz_market_metrics | 5720 | 468 |
| lf_biz_trade_merger_lex | 1393 | 190 |
| lf_biz_deal_announcement | 2229 | 250 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 194e4f166df30471ed5a6619c933c31a846339b6313abf53dabf5c335fb22357 | 39122bcdb12b975c527782fad85f9fdc1f59e93a58bbdac0ee94f83c6b24f135 |
| results/lf_votes.csv | c969ce23f62beda297474c41bf0a75d803441b6ff65e3ac64b9e3f23aa5a0bba | a492d6401b1b47752ba033a8c866ad2fc33e990fee1dc8164f98528e2e9fcab9 |
| Snorkel/weak_labels.csv | 2307d16ecd03efb863b061efb5d7c26a9fc631dd70cb068f53b22193f18331d4 | ae93d9028160bc65835c34bde72a7723c55cf7e9c030351cafc641e50d7a8ef3 |

</details>
