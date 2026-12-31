"""HuffPost 四分类初始规则。国际、体育、商业、科技分别为 0、1、2、3。"""

ABSTAIN = -1


def lf_world_diplomacy(text):
    """政府首脑、国际组织和外交活动（排除财经主线语境）。"""
    import re

    t = text.lower()
    if not re.search(r"\b(?:prime minister|foreign minister|parliament|"
                     r"presidential election|united nations|ambassadors?|"
                     r"diplomats?|peace talks)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:tax(?:es|ation)?|tax cuts?|bailouts?|budgets?|euro|"
                 r"eurozone|euro-zone|debt|deficits?|econom(?:y|ic|ics)|"
                 r"unemployment|hiring|fiscal|currenc(?:y|ies)|net worth|"
                 r"recession|inflation|markets?)\b", t):
        return ABSTAIN
    if re.search(r"\bambassador for\b", t):
        return ABSTAIN
    return 0


def lf_world_conflict(text):
    """武装冲突和难民危机。"""
    import re

    if re.search(r"\b(?:troops|air ?strikes?|ceasefire|militants?|hostages?|"
                 r"civil war|refugees?|suicide bomb\w*)\b", text.lower()):
        return 0
    return ABSTAIN


def lf_sports_events(text):
    """职业联赛和大型赛事。"""
    import re

    if re.search(r"\b(?:nfl|nba|mlb|nhl|olympics?|world cup|super bowl|"
                 r"world series|grand slam|playoffs)\b", text.lower()):
        return 1
    return ABSTAIN


def lf_sports_play(text):
    """运动项目、场上角色和得分方式（排除商业/科技语境）。"""
    import re

    t = text.lower()
    if not re.search(r"\b(?:football|soccer|baseball|basketball|tennis|hockey|"
                     r"quarterbacks?|goalkeepers?|touchdowns?|home runs?)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:business|entrepreneurs?|marketing|invest(?:ment|ors?|ing)|"
                 r"revenues?|econom(?:y|ic|ics)|stocks?|shareholders?|startups?|"
                 r"servers?|data centers?|space|nasa|robots?|satellites?|"
                 r"climate change|global warming|software|wireless)\b", t):
        return ABSTAIN
    return 1


def lf_business_companies(text):
    """企业经营和创业。"""
    import re

    if re.search(r"\b(?:ceos?|chief executive|entrepreneurs?|entrepreneurship|"
                 r"small business(?:es)?|business owners?|mergers?|corporate profits)\b", text.lower()):
        return 2
    return ABSTAIN


def lf_business_finance(text):
    """金融市场和宏观经济。"""
    import re

    if re.search(r"\b(?:wall street|stock market|share prices?|federal reserve|"
                 r"interest rates?|mortgages?|inflation|unemployment|minimum wage)\b", text.lower()):
        return 2
    return ABSTAIN


def lf_tech_devices(text):
    """消费电子产品和计算机技术。"""
    import re

    if re.search(r"\b(?:smartphones?|iphones?|android|laptops?|software|"
                 r"operating systems?|cybersecurity|artificial intelligence|virtual reality)\b", text.lower()):
        return 3
    return ABSTAIN


def lf_science_research(text):
    """科研发现和太空探索。"""
    import re

    if re.search(r"\b(?:scientists?|astronomers?|physicists?|researchers|"
                 r"nasa|astronauts?|spacecraft|galaxies|genome|fossils?)\b", text.lower()):
        return 3
    return ABSTAIN




def lf_world_geopolitics_lex(text):
    import re
    t = text.lower()
    strong_phrases = ['north korea', 'south korea', 'united nations', 'security council', 'human rights', 'foreign minister', 'prime minister', 'refugee crisis', 'peace talks', 'nuclear deal', 'military action', 'international community', 'world leaders', 'state department', 'white house', 'saudi arabia', 'middle east', 'south china sea', 'korean peninsula', 'central african republic', 'south sudan']
    strong_words = ['korea', 'afghanistan', 'syria', 'iraq', 'iran', 'israel', 'palestine', 'ukraine', 'russia', 'china', 'mexico', 'turkey', 'yemen', 'libya', 'somalia', 'venezuela', 'pakistan', 'nigeria', 'kenya', 'india', 'france', 'germany', 'britain', 'refugees', 'rohingya', 'taliban', 'nuclear', 'missile', 'missiles', 'sanctions', 'troops', 'military', 'protesters', 'protest', 'killed', 'murdered', 'murder', 'raped', 'arrested', 'detained', 'coup', 'militants', 'insurgents', 'genocide', 'humanitarian', 'diplomat', 'diplomats', 'embassy', 'ceasefire', 'airstrike', 'airstrikes', 'bombing', 'terrorist', 'terrorism', 'hostage', 'hostages', 'gunmen', 'extremists', 'jailed', 'sentenced']
    weak_words = ['president', 'government', 'officials', 'authorities', 'minister', 'parliament', 'election', 'rights', 'violence', 'attacks', 'border', 'leader', 'leaders', 'amid', 'crisis', 'war', 'conflict', 'police', 'court', 'prison', 'security', 'country', 'countries']
    neg_words = ['nfl', 'nba', 'nhl', 'mlb', 'touchdown', 'playoffs', 'basketball', 'football', 'baseball', 'coach', 'quarterback', 'league', 'championship', 'stock', 'stocks', 'shares', 'nasdaq', 'revenue', 'quarterly', 'profit', 'startup', 'marketing', 'customers', 'industry', 'software', 'device', 'gadget', 'facebook', 'google', 'twitter', 'internet', 'cyber', 'movie', 'film', 'celebrity', 'album', 'singer', 'actress', 'actor', 'fashion', 'recipe']
    sh = 0
    for p in strong_phrases:
        if p in t:
            sh += 1
    for w in strong_words:
        if re.search(r'\\b' + w + r'\\b', t):
            sh += 1
    wh = 0
    for w in weak_words:
        if re.search(r'\\b' + w + r'\\b', t):
            wh += 1
    score = sh + 0.5 * wh
    neg = 0
    for w in neg_words:
        if re.search(r'\\b' + w + r'\\b', t):
            neg += 1
    score = score - 0.5 * neg
    if score >= 2.0:
        return 0
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_world_geopolitics_lex]
