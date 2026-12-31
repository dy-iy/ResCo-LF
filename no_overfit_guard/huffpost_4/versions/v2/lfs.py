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




def lf_business_enterprise(text):
    import re
    t = text.lower()
    strong = ['business', 'businesses', 'founder', 'founders', 'founded', 'startup', 'startups', 'start-up', 'entrepreneur', 'entrepreneurs', 'marketing', 'corporate', 'wall street', 'wall st', 'lobbyist', 'lobbyists', 'financial', 'economy', 'economic', 'industry', 'industries']
    general = ['company', 'companies', 'customer', 'customers', 'worker', 'workers', 'job', 'jobs', 'tax', 'taxes', 'bank', 'banks', 'banking', 'investor', 'investors', 'investment', 'revenue', 'profit', 'profits', 'sale', 'sales', 'merger', 'acquisition', 'firm', 'firms', 'brand', 'brands', 'retail', 'owner', 'owners', 'launched', 'executive', 'executives', 'chief executive', 'ltd']
    hits = 0
    strong_hit = False
    for term in strong + general:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            hits += 1
            if term in strong:
                strong_hit = True
    if (hits >= 2 and strong_hit) or hits >= 3:
        return 2
    return -1

def lf_scitech_digital_tech(text):
    import re
    t = text.lower()
    strong = ['facebook', 'google', 'apple', 'microsoft', 'twitter', 'instagram', 'software', 'internet', 'cyber', 'smartphone', 'smartphones', 'algorithm', 'algorithms', 'artificial intelligence', 'robot', 'robots', 'social media', 'hacker', 'hackers', 'data', 'privacy', 'device', 'devices', 'computer', 'computers', 'laptop', 'laptops', 'website', 'websites', 'platform', 'technology', 'tech', 'app', 'apps']
    context = ['online', 'digital', 'web', 'phone', 'phones', 'mobile', 'screen', 'video', 'photo', 'photos', 'camera', 'user', 'users', 'network', 'cloud', 'security', 'startup', 'company']
    hits = 0
    strong_hit = False
    for term in strong + context:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            hits += 1
            if term in strong:
                strong_hit = True
    if (hits >= 2 and strong_hit) or hits >= 3:
        return 3
    return -1

def lf_world_civil_unrest(text):
    import re
    t = text.lower()
    strong = ['protesters', 'protests', 'crackdown', 'terrorism', 'terrorist', 'rohingya', 'human rights', 'refugees', 'asylum', 'arrested', 'detained']
    general = ['authorities', 'officials', 'police', 'military', 'killed', 'murder', 'journalist', 'leader', 'court', 'ban', 'amid', 'rights group', 'investigation']
    hits = 0
    strong_hit = False
    for term in strong + general:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            hits += 1
            if term in strong:
                strong_hit = True
    if hits >= 2 and strong_hit:
        return 0
    return -1

def lf_world_geopolitics(text):
    import re
    t = text.lower()
    strong = ['north korea', 'south korea', 'missile', 'nuclear', 'rohingya', 'ceasefire', 'airstrike', 'sanctions', 'refugees', 'asylum']
    general = ['diplomatic', 'diplomat', 'united nations', 'foreign minister', 'summit', 'border', 'troops', 'military', 'leader', 'officials', 'authorities', 'protesters', 'killed', 'rights']
    hits = 0
    strong_hit = False
    for term in strong + general:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            hits += 1
            if term in strong:
                strong_hit = True
    if (hits >= 2 and strong_hit) or hits >= 3:
        return 0
    return -1

def lf_scitech_science_body(text):
    import re
    t = text.lower()
    strong = ['science', 'scientific', 'scientist', 'scientists', 'brain', 'ancient', 'species', 'nasa', 'space', 'medicine', 'medical', 'pain', 'museum', 'discovered', 'discovery', 'evolution', 'dna', 'genetic', 'neanderthal', 'universe', 'physics', 'biology']
    general = ['study', 'studies', 'earth', 'suggests', 'suggest', 'human', 'humans', 'health', 'disease', 'virus', 'cell', 'cells', 'research', 'bone', 'bones', 'climate', 'planet', 'telescope', 'experiment', 'laboratory', 'chemical', 'drug', 'drugs']
    hits = 0
    strong_hit = False
    for term in strong + general:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            hits += 1
            if term in strong:
                strong_hit = True
    if (hits >= 2 and strong_hit) or hits >= 3:
        return 3
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_business_enterprise, lf_scitech_digital_tech, lf_world_civil_unrest, lf_world_geopolitics, lf_scitech_science_body]
