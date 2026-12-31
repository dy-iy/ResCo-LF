# v1 → v3

本轮决策：新增 LF。CoverageSynthesizer: 主攻World与Business残差子簇，辅以Sci/Tech，词典净分与词类组合扩召回；PrecisionSurgeon: 三项均保留并加通用语境守卫收紧边界，无删除项

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_world_geopol_lex` | CoverageSynthesizer | World:地缘实体词与官方安全词共现计数，覆盖朝鲜类 |
| 新增 | `lf_scitech_science_tech_lex` | CoverageSynthesizer | Sci/Tech:科研词与平台设备词组合计数，扩科技召回 |
| 新增 | `lf_business_commerce_lex` | CoverageSynthesizer | Business:商业栏目短语加市场消费与雇主词计数扩召回 |
| 新增 | `lf_business_workforce_lex` | CoverageSynthesizer | Business:就业劳动词两处以上命中，覆盖裁员招聘残差 |
| 新增 | `lf_world_protest_rights` | CoverageSynthesizer | World:抗议示威与官方或伤亡双线索命中，补抗议类残差 |
