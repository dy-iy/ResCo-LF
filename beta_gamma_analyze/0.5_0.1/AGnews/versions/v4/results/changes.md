# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 优先补Business三类互补规则，并强化World伤亡事件与Sci/Tech网络服务覆盖；PrecisionSurgeon: 三个LF均无删除收益，改用词边界匹配加语境守卫收紧误伤

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_business_corporate_action` | PrecisionSurgeon | 改为整词匹配，避免 stake→mistake、ipo→词内子串误触 |
| 修改 | `lf_biz_bankruptcy_distress` | PrecisionSurgeon | 需公司主体语境并屏蔽主权债务外交报道，去掉debt自触发 |
| 新增 | `lf_biz_company_deal_lexicon` | CoverageSynthesizer | Business: 公司交易与能源商业词簇平衡 |
| 新增 | `lf_tech_web_services` | CoverageSynthesizer | Sci/Tech: 网络服务与消费科技词簇 |
| 新增 | `lf_world_casualty_official` | CoverageSynthesizer | World: 伤亡/袭击事件叠加官方消息源 |
