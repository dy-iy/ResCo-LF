# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增4条垃圾引流规则与1条闲聊观点规则，并对三条问题LF做收紧或删除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_feature_question` | JointAgent | 要求疑问词并排除链接/免费/站点/下载等推广语境 |
| 新增 | `lf_gift_voucher_offer` | JointAgent | 免费礼品卡/ iTunes/亚马逊等加兑换码步骤，覆盖spam簇0 |
| 新增 | `lf_shortlink_bait` | JointAgent | 短链配合免费/领取/站点引导，覆盖spam簇2 |
| 新增 | `lf_casual_opinion` | JointAgent | 第一人称观点/闲聊反应且无引流词，覆盖non-spam |
| 新增 | `lf_search_promo` | JointAgent | 引导搜索免费/赠品/盈利站点，覆盖spam簇1及变体 |
