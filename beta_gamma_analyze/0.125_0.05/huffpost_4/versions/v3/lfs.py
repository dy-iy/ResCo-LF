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




def lf_world_geo_conflict_lex(text):
    import re
    t = text.lower()
    world_terms = ["north korea", "south korea", "korea", "nuclear", "missile", "missiles", "military", "protesters", "protests", "authorities", "officials", "government", "minister", "president", "election", "parliament", "refugees", "killed", "murdered", "attack", "bombing", "ceasefire", "sanctions", "summit", "troops", "rights", "rohingya", "myanmar", "syria", "iran", "iraq", "afghanistan", "pakistan", "ukraine", "russia", "israel", "palestinian", "border", "crisis", "security forces", "united nations", "foreign minister", "prime minister"]
    rival_terms = ["game", "team", "player", "coach", "season", "championship", "company", "business", "marketing", "financial", "economy", "stock", "startup", "software", "device", "facebook", "google", "science", "study"]
    wh = 0
    for w in world_terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            wh += 1
    rh = 0
    for w in rival_terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            rh += 1
    if wh >= 2 and wh > rh:
        return 0
    return -1

def lf_business_workplace_lex(text):
    import re
    t = text.lower()
    biz_terms = ["business", "company", "companies", "corporate", "marketing", "jobs", "job cuts", "workers", "employees", "customers", "financial", "economy", "tax", "taxes", "wall st", "wall street", "banks", "bank", "investment", "investors", "profit", "profits", "revenue", "sales", "startup", "startups", "entrepreneur", "founder", "industry", "market", "shares", "stocks", "merger", "acquisition", "layoffs", "hiring", "wages", "salaries", "retail", "manufacturing", "trade", "tariff", "small business", "business owner", "workforce"]
    rival_terms = ["game", "team", "player", "coach", "season", "championship", "korea", "military", "protesters", "killed", "refugees", "election", "minister", "software", "device", "science", "study", "brain", "space", "cyber", "facebook", "google", "apple"]
    bh = 0
    for w in biz_terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            bh += 1
    rh = 0
    for w in rival_terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            rh += 1
    if bh >= 2 and bh > rh:
        return 2
    return -1

def lf_scitech_discovery_lex(text):
    import re
    t = text.lower()
    sci_terms = ["science", "scientific", "scientists", "study", "studies", "research", "discovery", "discovered", "experiment", "space", "nasa", "telescope", "planet", "planets", "galaxy", "universe", "earth", "species", "evolution", "dna", "gene", "genes", "cells", "brain", "ancient", "fossil", "bones", "medical", "medicine", "meds", "vaccine", "disease", "patients", "technology", "technologies", "internet", "cyber", "software", "app", "apps", "computer", "computers", "robot", "robots", "artificial intelligence", "virtual reality", "google", "facebook", "twitter", "apple", "microsoft"]
    rival_terms = ["game", "team", "player", "coach", "season", "championship", "company", "business", "marketing", "financial", "economy", "stock", "startup", "korea", "military", "protesters", "killed", "refugees", "election", "president", "minister"]
    sh = 0
    for w in sci_terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            sh += 1
    rh = 0
    for w in rival_terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            rh += 1
    if sh >= 2 and sh > rh:
        return 3
    return -1

def lf_business_founder_pattern(text):
    import re
    t = text.lower()
    profile = r'\b(founder|co-founder|cofounder|entrepreneur|startup|start-up|small business|business owner|managing director|women in business|in business|q&a with|cmo|chief marketing officer)\b'
    biz = r'\b(company|companies|firm|agency|business|clients|customers|employees|marketing|brand|launched|acquired|acquisition|revenue|sales|services|consulting|training|development|group|ltd|inc)\b'
    if re.search(profile, t) and re.search(biz, t):
        return 2
    return -1

def lf_world_authority_pattern(text):
    import re
    t = text.lower()
    violence = r'\b(killed|murdered|slain|shot dead|stabbing|bombing|attack|attacks|militant|militants|insurgent|insurgents|terrorism|terrorist|terrorists|rape|raped|abducted|kidnapped|refugee|refugees|protest|protests|protester|protesters|crackdown|airstrike|missile|missiles)\b'
    context = r'\b(police|authorities|officials|government|minister|president|army|military|court|united nations|north korea|south korea|myanmar|rohingya|pakistan|afghanistan|syria|iraq|iran|israel|palestinian|ukraine|russia|nigeria|kenya|somalia|yemen|libya|turkey|india|bangladesh|sri lanka|philippines|indonesia|mexico|brazil|venezuela)\b'
    if re.search(violence, t) and re.search(context, t):
        return 0
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_world_geo_conflict_lex, lf_business_workplace_lex, lf_scitech_discovery_lex, lf_business_founder_pattern, lf_world_authority_pattern]
