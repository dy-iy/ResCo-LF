# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 3条扫1类：角色规范、泛化贬损、第一人称评判；2条扫0类：引语格言与节目话题；PrecisionSurgeon: 收紧免责转折至群体概括并加反歧视守卫；为链接提及女性补充否定/限制类敌意模式。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_new_nonsexist_link_women_topic` | PrecisionSurgeon | 补全女性+禁止/不该类概括及wrong for模式，修复漏检且保留覆盖 |
| 新增 | `lf_new_nonsexist_mkr_show_talk` | CoverageSynthesizer | 0类：节目语境针对个人的辱骂评论，无性别群体泛化则非歧视 |
| 新增 | `lf_new_sexist_role_prescription` | CoverageSynthesizer | 1类：妻子应居家、女性不该工作的角色规范命令句，覆盖stay-home子簇 |
| 新增 | `lf_new_sexist_first_person_judgment` | CoverageSynthesizer | 1类：第一人称否定评判、体育话题排斥、抱歉但转折，覆盖低召回簇 |
| 新增 | `lf_new_sexist_gender_negative_gen` | CoverageSynthesizer | 1类：负面特质/无能归于女性群体的泛化断言，覆盖主残差簇 |
