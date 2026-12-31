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




def lf_tech_platform_research_lex(text):
    low = text.lower()
    score = 0
    for w in ['facebook', 'google', 'twitter', 'instagram', 'social media', 'cyber', 'hacker', 'hacking', 'nasa', 'spacex', 'neanderthal', 'dna', 'fossil', 'archaeologists', 'astronomers', 'telescope', 'neuroscience', 'artificial intelligence', 'virtual reality', 'smartphone', 'software', 'algorithm', 'data breach', 'microsoft', 'youtube', 'netflix', 'smartwatch']:
        if w in low:
            score += 3
    for w in ['technology', 'tech', 'internet', 'online', 'app', 'apps', 'website', 'digital', 'computer', 'laptop', 'robot', 'robots', 'science', 'scientists', 'study', 'studies', 'research', 'brain', 'brain surgery', 'ancient', 'species', 'evolution', 'museum', 'planet', 'mars', 'moon', 'humans', 'device', 'devices', 'apple', 'gadget', 'gadgets', 'streaming']:
        if w in low:
            score += 2
    for w in ['data', 'privacy', 'security', 'discovery', 'suggests', 'universe', 'galaxy', 'climate', 'ocean', 'biology', 'physics', 'laboratory', 'experiment', 'space', 'meds', 'medicine', 'medication']:
        if w in low:
            score += 1
    biz = 0
    for w in ['revenue', 'profit', 'stocks', 'stock', 'shares', 'earnings', 'investors', 'quarterly', 'sales', 'merger', 'acquisition', 'wall street', 'ipo', 'valuation']:
        if w in low:
            biz += 1
    if biz >= 2:
        return -1
    if biz >= 1 and score < 6:
        return -1
    if score >= 3:
        return 3
    return -1

def lf_world_geopolitics_lex(text):
    low = text.lower()
    strong = 0
    for w in ['korea', 'north korea', 'south korea', 'nuclear', 'kim jong', 'missile', 'missiles', 'rohingya', 'ceasefire', 'airstrike', 'militants', 'extremist', 'extremists', 'human rights', 'united nations', 'security council', 'refugee', 'refugees', 'myanmar', 'killed', 'protesters', 'troops', 'diplomatic', 'sanctions', 'insurgents', 'gunmen', 'suicide bombing', 'government forces', 'military coup']:
        if w in low:
            strong += 1
    if strong == 0:
        return -1
    medium = 0
    for w in ['authorities', 'officials', 'president', 'government', 'military', 'border', 'summit', 'protest', 'protests', 'rights', 'war', 'conflict', 'attack', 'bombing', 'leader', 'minister', 'police', 'arrested', 'court', 'election', 'violence', 'crisis', 'foreign', 'diplomacy', 'soldiers', 'army', 'rebel', 'rebels']:
        if w in low:
            medium += 1
    if strong * 2 + medium >= 3:
        return 0
    return -1

def lf_business_workforce_lex(text):
    low = text.lower()
    strong = 0
    for w in ['business', 'jobs', 'job cuts', 'layoffs', 'workers', 'employees', 'unemployment', 'wages', 'minimum wage', 'workforce', 'hiring', 'marketing', 'customers', 'corporate', 'wall street', 'wall st', 'stock market', 'investors', 'revenue', 'profit', 'retail', 'tariffs', 'merger', 'acquisition', 'small business', 'entrepreneur', 'startup']:
        if w in low:
            strong += 1
    if strong == 0:
        return -1
    medium = 0
    for w in ['company', 'companies', 'economy', 'economic', 'financial', 'bank', 'banks', 'tax', 'taxes', 'market', 'sales', 'industry', 'trade', 'firm', 'executive', 'consumer', 'consumers', 'prices', 'costs', 'budget', 'debt', 'loan', 'loans', 'investment']:
        if w in low:
            medium += 1
    tech_guard = 0
    for w in ['apple', 'google', 'facebook', 'microsoft', 'smartphone', 'software', 'app', 'apps', 'internet', 'social media', 'nasa', 'space', 'brain', 'science', 'scientists']:
        if w in low:
            tech_guard += 1
    if strong * 2 + medium >= 3:
        if tech_guard >= 2 and strong < 2:
            return -1
        return 2
    return -1

def lf_world_justice_protest_lex(text):
    low = text.lower()
    strong = 0
    for w in ['terrorism', 'terrorist', 'terror attack', 'suicide bombing', 'gunmen', 'militants', 'extremists', 'insurgents', 'rohingya', 'refugees', 'ceasefire', 'airstrike', 'protesters', 'demonstrators', 'protests', 'protests erupt', 'human rights', 'kidnapped', 'abducted', 'arrested under', 'detained', 'jailed', 'sentenced', 'military coup', 'government forces', 'north korea', 'south korea', 'nuclear', 'myanmar', 'rape', 'raped', 'murdered', 'outbreak', 'measles', 'quarantine', 'virus', 'epidemic']:
        if w in low:
            strong += 1
    if strong == 0:
        return -1
    medium = 0
    for w in ['killed', 'died', 'death', 'police', 'authorities', 'officials', 'court', 'trial', 'investigation', 'government', 'president', 'minister', 'border', 'war', 'conflict', 'violence', 'crisis', 'health', 'disease', 'cases', 'attack', 'bombing', 'armed', 'responsible', 'claimed', 'journalist', 'activist', 'witnesses']:
        if w in low:
            medium += 1
    if strong * 2 + medium >= 3:
        return 0
    return -1

def lf_business_founder_profile(text):
    low = text.lower()
    if 'women in business' in low:
        return 2
    founders = 0
    for w in ['founder', 'entrepreneur', 'startup', 'start-up', 'managing director', 'sole-owner', 'small business owner']:
        if w in low:
            founders += 1
    business_terms = 0
    for w in ['business', 'company', 'ltd', ' inc', ' q&a', 'interview', 'marketing', 'customers', 'brand', 'launched', 'founded', 'firm']:
        if w in low:
            business_terms += 1
    if founders >= 1 and business_terms >= 2:
        return 2
    if founders >= 2:
        return 2
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_tech_platform_research_lex, lf_world_geopolitics_lex, lf_business_workforce_lex, lf_world_justice_protest_lex, lf_business_founder_profile]
