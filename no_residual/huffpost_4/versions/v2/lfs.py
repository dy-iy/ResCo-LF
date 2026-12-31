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




def lf_business_market_consumer(text):
    t = text.lower()
    biz = {"economy": 2, "economic": 2, "market": 1, "stock": 2, "investor": 2, "earnings": 2, "revenue": 2, "profit": 2, "sales": 1, "consumer": 2, "retail": 2, "housing": 2, "home sales": 2, "oil price": 2, "gas price": 2, "inflation": 2, "unemployment": 2, "jobs": 1, "tax": 1, "debt": 1, "trade": 1, "tariff": 2, "wall street": 2, "s&p": 2, "nasdaq": 2, "gdp": 2, "interest rate": 2}
    other = {"touchdown": 3, "quarterback": 3, "coach": 2, "game": 1, "scientist": 2, "research": 2, "nasa": 2, "software": 2, "internet": 1, "app": 1}
    bscore = 0
    oscore = 0
    for w, wt in biz.items():
        if w in t:
            bscore += wt
    for w, wt in other.items():
        if w in t:
            oscore += wt
    if bscore >= 2 and bscore > oscore:
        return 2
    return -1

def lf_tech_internet_platform(text):
    t = text.lower()
    terms = ["internet", "online", "website", "app", "social media", "software", "cyber", "privacy", "digital", "algorithm", "artificial intelligence", "robot", "data breach", "smartphone", "tech company", "silicon valley", "platform", "facebook", "twitter", "google"]
    hits = 0
    for w in terms:
        if w in t:
            hits += 1
    if hits >= 2:
        return 3
    if "social media" in t or "data breach" in t or "artificial intelligence" in t or "silicon valley" in t or "tech company" in t:
        return 3
    return -1

def lf_world_disaster(text):
    t = text.lower()
    disaster = ["earthquake", "hurricane", "typhoon", "flood", "wildfire", "volcano", "tsunami", "landslide", "magnitude", "disaster", "storm"]
    impact = ["killed", "injured", "death toll", "rescue", "evacuat", "struck", "hit", "hits"]
    d = False
    i = False
    for w in disaster:
        if w in t:
            d = True
    for w in impact:
        if w in t:
            i = True
    if d and i:
        return 0
    return -1

def lf_world_geopolitics(text):
    t = text.lower()
    terms = ["election", "president", "prime minister", "parliament", "government", "minister", "sanctions", "diplomatic", "treaty", "border", "protest", "refugee", "united nations", "nato", "summit", "coalition", "opposition", "coup", "troops", "foreign minister"]
    hits = 0
    for w in terms:
        if w in t:
            hits += 1
    if hits >= 2:
        return 0
    return -1

def lf_business_workplace(text):
    t = text.lower()
    terms = ["leadership", "workplace", "employee", "manager", "career", "hiring", "boss", "productivity", "resume", "job interview", "company culture", "remote work", "work life", "entrepreneur", "small business"]
    hits = 0
    for w in terms:
        if w in t:
            hits += 1
    if hits >= 2:
        return 2
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_business_market_consumer, lf_tech_internet_platform, lf_world_disaster, lf_world_geopolitics, lf_business_workplace]
