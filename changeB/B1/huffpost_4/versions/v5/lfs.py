"""HuffPost 四分类初始规则。国际、体育、商业、科技分别为 0、1、2、3。"""

ABSTAIN = -1


def lf_world_diplomacy(text):
    """政府首脑、国际组织和外交活动。"""
    import re

    if re.search(r"\b(?:prime minister|foreign minister|parliament|presidential election|"
                 r"united nations|ambassadors?|diplomats?|peace talks)\b", text.lower()):
        return 0
    return ABSTAIN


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
    """运动项目、场上角色和得分方式。"""
    import re

    if re.search(r"\b(?:football|soccer|baseball|basketball|tennis|hockey|"
                 r"quarterbacks?|goalkeepers?|touchdowns?|home runs?)\b", text.lower()):
        return 1
    return ABSTAIN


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




def lf_world_intl_lex(text):
    import re
    t = text.lower()
    strong = ("north korea", "south korea", "korea", "myanmar", "rohingya", "refugee", "ceasefire", "airstrike", "sanction", "united nations", "foreign ministry", "prime minister", "parliament", "diplomat", "militant", "insurgent", "troops", "asylum", "venezuela", "syria", "israel", "palestinian", "kremlin", "putin", "human rights", "war crime", "peace talks", "summit", "taliban", "isis", "gaza", "ukraine", "brexit", "nato", "missile", "nuclear", "border")
    weak = ("president", "official", "authorit", "protest", "military", "government", "leader", "amid", "killed", "election", "violence", "arrest", "court", "police", "minister", "ban", "vote")
    sh = 0
    for w in strong:
        if w in t:
            sh += 1
    wh = 0
    for w in weak:
        if w in t:
            wh += 1
    if sh >= 2 or (sh >= 1 and 2 * sh + wh >= 4):
        return 0
    return -1



def lf_business_core_lex(text):
    import re
    t = text.lower()
    strong = [r"business(es|man|woman|men|women)?", r"compan(y|ies)", r"corporat(e|ion|ions)", r"marketing", r"customer(s)?", r"industr(y|ies)", r"financial", r"econom(y|ic|ies)", r"startup(s)?", r"start-up(s)?", r"entrepreneur(s|ial)?", r"retail(er|ers)?", r"investor(s)?", r"shareholder(s)?", r"profit(s|able)?", r"revenue(s)?", r"merger(s)?", r"acquisition(s)?", r"wall st(reet)?"]
    weak = [r"worker(s)?", r"job(s)?", r"employee(s)?", r"hiring", r"sales", r"tax(es|ation)?", r"lenders?", r"debt", r"loan(s)?", r"salary", r"wages?", r"earnings", r"funding", r"stocks?"]
    s_hits = 0
    for p in strong:
        if re.search(r"\b" + p + r"\b", t):
            s_hits += 1
    w_hits = 0
    for p in weak:
        if re.search(r"\b" + p + r"\b", t):
            w_hits += 1
    if s_hits >= 2:
        return 2
    if s_hits >= 1 and w_hits >= 2:
        return 2
    if s_hits == 0 and w_hits >= 3:
        return 2
    return -1



def lf_sports_compete_pattern(text):
    import re
    t = text.lower()
    if re.search(r'\b(vs\.?|versus)\b', t) and re.search(r'live|watch|follow|game|schedule|preview', t):
        return 1
    if re.search(r'\b(watch|follow) live\b', t):
        return 1
    terms = ['game', 'games', 'win', 'wins', 'won', 'team', 'teams', 'player', 'players', 'coach', 'coaches', 'fans', 'athletes', 'championship', 'league', 'season', 'playoffs', 'playoff', 'bracket', 'brackets', 'schedule', 'score', 'scoring', 'touchdown', 'goal', 'goals', 'match', 'matches', 'roster', 'tournament', 'ncaa', 'nba', 'nfl', 'mlb']
    c = sum(1 for w in terms if re.search(r'\b' + w + r'\b', t))
    if c >= 2:
        return 1
    if re.search(r'\b(game|games|match|matches)\b', t) and re.search(r'\b(sunday|saturday|monday|night|today|tonight)\b', t):
        return 1
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_world_intl_lex, lf_business_core_lex, lf_sports_compete_pattern]
