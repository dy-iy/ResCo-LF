# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准spam的搜索引流、收入调查、产品报价、名人诱饵子簇，辅以音乐感想ham语义平衡。；PrecisionSurgeon: 收紧视频评价触发：互动诱导与条件句先弃权，保留真实评价；同时给出删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_video_opinion` | PrecisionSurgeon | 新增求赞求评与条件互动诱导守卫，避免把互动诱导判为ham。 |
| 新增 | `lf_check_out_girl_search_spam` | CoverageSynthesizer | 覆盖check out/search up引流及第三方人物搜索子簇 |
| 新增 | `lf_music_reflection_lexicon_ham` | CoverageSynthesizer | 音乐/歌曲感想与评价，排除推广线索 |
| 新增 | `lf_survey_income_claim_spam` | CoverageSynthesizer | 覆盖调查赚钱、月收入承诺的推广子簇 |
| 新增 | `lf_secret_bait_link_spam` | CoverageSynthesizer | 覆盖名人隐私诱饵配外链的钓鱼推广 |
