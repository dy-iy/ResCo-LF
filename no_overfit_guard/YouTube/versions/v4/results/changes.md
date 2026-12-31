# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 瞄准spam残差子簇：评论区刷赞并请求点赞、引导搜索推广、短链和HTML跳转、全大写CHECK OUT喊话；补充ham类中怀旧式提问“谁还在看”。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_search_direct_promo` | CoverageSynthesizer | 引导观众自行搜索或查找作品名，属于典型站外引流 |
| 新增 | `lf_link_shortener_or_anchor` | CoverageSynthesizer | 短链域名或HTML锚点，并附外链或粘贴引导，是垃圾推广结构 |
| 新增 | `lf_comment_upvote_plea` | CoverageSynthesizer | 当向观众打招呼+请求点赞评论+情感请求，并排除普通求赞 |
| 新增 | `lf_allcaps_checkout_shout` | CoverageSynthesizer | 全大写CHECK OUT+短文本或伪标题，是未覆盖的喊话式推广 |
