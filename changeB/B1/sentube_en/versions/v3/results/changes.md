# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 主攻non-spam召回：语篇观点、疑问对话、短口语幽默；辅以赠卡漏斗与URL诈骗spam；PrecisionSurgeon: 收紧提问、频道推广、评测三处LF的推广守卫，并为低精度/正delta的LF附删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_new_url_scam` | CoverageSynthesizer | spam：短链/站点+暴富引导或站内推广话术 |
