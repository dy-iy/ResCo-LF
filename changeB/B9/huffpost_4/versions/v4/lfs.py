"""HuffPost 四分类初始规则。国际、体育、商业、科技分别为 0、1、2、3。"""

ABSTAIN = -1


def lf_world_diplomacy(text):
    import re

    t = text.lower()
    if re.search(r"\b(?:prime minister|foreign minister|parliament|presidential election|united nations|ambassador to|goodwill ambassador|diplomats?|peace talks)\b", t):
        if re.search(r"\b(?:bailout|budget|tax cuts?|taxes|euro[- ]?zone|euros?|economy|economic|net worth|deficit|debt|gdp|inflation|stocks?|hiring|investors?|revenue|billions?|soccer|football|olympics?|world cup)\b", t):
            return ABSTAIN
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
    import re

    t = text.lower()
    if re.search(r"\b(?:football|soccer|baseball|basketball|tennis|hockey|quarterbacks?|goalkeepers?|touchdowns?|home runs?)\b", t):
        if re.search(r"\b(?:servers?|data|investments?|business|economy|economic|energy|grid|entrepreneurs?|marketers?|stocks?|revenue|ceos?|corporate|space|nasa|scientists?|researchers?|study|studies|presidential election|presidents?|prime minister|diplomats?|parliament|covid\w*|coronavirus|pandemic)\b", t):
            return ABSTAIN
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




def lf_tech_platform_and_science(text):
    import re
    t = text.lower()
    tech_core = r'\b(cyber\w*|software|android|virtual reality|artificial intelligence|social media|algorithm\w*)\b'
    sci_core = r'\b(science|scientists?|brain|species|fossils?|dna|genetic\w*|nasa|planet|universe|neanderthal\w*|archaeolog\w*)\b'
    biz = r'\b(earnings|revenue|profits?|stocks?|investors?|wall st|merger|acquisition|job seekers?|jobs?|hiring|careers?|customers?|marketing|tax cuts?|economy|business)\b'
    labor = r'\b(jobs?|job seekers?|hiring|careers?|workers?|unemploy\w*|labor|employment)\b'
    sport = r'\b(nfl|nba|mlb|nhl|super bowl|world series|playoffs|olympics?|world cup|skiing|snowboarding|match|tournament|league|roster|quarterback|coach)\b'
    if re.search(r'\b(facebook|google|apple|twitter|microsoft|silicon valley|cyber\w*|cybersecurity|internet|smartphone|android|software|algorithm\w*|social media|artificial intelligence|virtual reality|robots?|apps?)\b', t):
        if re.search(biz, t) and not re.search(tech_core, t):
            return -1
        if re.search(sport, t) and not re.search(tech_core, t):
            return -1
        if re.search(labor, t) and not re.search(r'\b(science|scientists?|research\w*|study|studies|algorithm\w*)\b', t):
            return -1
        return 3
    if re.search(r'\b(nfl|nba|mlb|nhl|super bowl|world series|playoffs)\b', t) and not re.search(tech_core, t):
        return -1
    if re.search(r'\b(science|scientists?|brain|ancient|species|evolution|fossils?|dna|genetic\w*|nasa|planet|universe|neanderthal\w*|archaeolog\w*)\b', t):
        return 3
    if re.search(r'\b(study|studies|research\w*)\b', t) and re.search(r'\b(discover\w*|found|reveal\w*|suggest\w*|could|may|shows?)\b', t):
        if re.search(biz, t) and not re.search(sci_core, t):
            return -1
        return 3
    return -1

def lf_business_labor_market_lex(text):
    import re
    if re.search(r'Steve\s+Jobs', text, re.I):
        return -1
    t = text.lower()
    patterns = ['jobs?', 'workers?', 'employees?', 'employers?', 'layoffs?', 'hiring', 'unemployment', 'wages?', 'labor', 'workforce', 'wall st', 'tax(?:es)?', 'econom(?:y|ic)', 'corporate', 'compan(?:y|ies)', 'customers?', 'marketing', 'financial', 'banks?', 'lobbyists?', 'regulations?', 'revenue', 'profits?', 'stock', 'investors?', 'business']
    hits = 0
    strong = False
    for pat in patterns:
        if re.search(r'\b' + pat + r'\b', t):
            hits += 1
            if pat in ('wall st', 'unemployment', 'workforce', 'layoffs?', 'jobs?', 'wages?', 'lobbyists?', 'hiring'):
                strong = True
    if hits >= 2:
        return 2
    if strong and re.search(r'\b(company|companies|business|firms?|banks?|econom\w*|markets?|workers?|employees?)\b', t):
        return 2
    return -1

def lf_world_geopolitical_events(text):
    import re
    t = text.lower()
    if not re.search(r'\b(north korea|south korea|korea|myanmar|rohingya|pakistan|israel|palestin\w*|syria|iran|iraq|afghanistan|venezuela|nigeria|ukraine|russia|china|taiwan|bangladesh|yemen|libya|sudan|ireland|ira|nato|united nations|foreign ministry)\b', t):
        return -1
    if re.search(r'\b(missile|missiles|nuclear|military|troops|airstrike|airstrikes|ceasefire|sanctions|refugees?|protesters?|protests?|killed|kills|murder\w*|raped|arrested|detained|invasion|terror\w*|militants?|coup|election|summit|diplomat\w*)\b', t):
        return 0
    return -1

def lf_world_authority_unrest(text):
    import re
    t = text.lower()
    if not re.search(r'\b(officials?|authorities|police|government|ministry|state media|state-run|spokesman|spokeswoman|prime minister|foreign ministry)\b', t):
        return -1
    if re.search(r'\b(nfl|nba|mlb|nhl|quarterback|touchdown|super bowl)\b', t):
        return -1
    if re.search(r'\b(cyber\w*|ransomware|malware|hack\w*|iphone|encryption|software|smartphone|apps?)\b', t) and not re.search(r'\b(militants?|insurgents?|sanctions|refugees?|troops?|military|airstrikes?|bombing|protesters?|curfew)\b', t):
        return -1
    if re.search(r'\b(tax\w*|budget|hiring|jobs?|economy|economic|markets?|stocks?|earnings|revenue|ceo|investors?|business)\b', t) and not re.search(r'\b(killed|murder\w*|arrested|detained|jailed|bomb\w*|shooting|militants?|terror\w*|sanctions|refugees?|troops?|military)\b', t):
        return -1
    if re.search(r'\b(killed|murder\w*|arrested|detained|jailed|protesters?|protests?|violence|attacks?|bomb\w*|shooting|rape\w*|refugees?|curfew|terror\w*|abducted|kidnapped|militants?|sanctions)\b', t):
        return 0
    return -1

def lf_business_founder_profile(text):
    import re
    t = text.lower()
    if not re.search(r'\b(women in business|founder|co-founder|cofounder|founded|entrepreneur\w*|startup|start-up|sole owner|sole-owner)\b', t):
        return -1
    if re.search(r'\b(company|ltd|inc|llc|business|marketing|clients?|customers?|acquired|revenue|employees|firm|brand)\b', t):
        return 2
    return -1



def lf_sports_star_highlight(text):
    import re
    t = text.lower()
    strong = re.search(r'\b(lebron|dunk|dunks|all-star|all star|mvp|rookie|championship|playoff|playoffs|touchdown|home run|jumpshot|jump shot|full-court shot|buzzer-beater|game-winner)\b', t)
    generic = set(re.findall(r'\b(game|win|wins|player|coach|team|fans|athlete|athletes|season|match|goal|score|shot|court|ball|basketball|baseball|soccer|tennis|golfer|roster|injury|league|tournament|star)\b', t))
    if strong and generic:
        return 1
    if len(generic) >= 2 and not re.search(r'\b(company|business|president|killed|authorities|stock|market|tech|software|book|movie|film)\b', t):
        return 1
    return ABSTAIN

def lf_world_incident_authority(text):
    import re
    t = text.lower()
    incident = re.search(r'\b(killed|dies|died|dead|fatal|fire|flames|engulfed|crash|collapsed|flood|storm|earthquake|quake|landslide|missing|rescue|evacuated|evacuation|attack|shooting|bomb|blast|explosion|arrested|detained|sentenced|militant|troops|soldiers|refugee|held by)\b', t)
    authority = re.search(r'\b(authorities|officials|police|government|president|minister|court|military|army|country|nation|foreign ministry|united nations|spokesman|spokesperson|state media)\b', t)
    if incident and authority:
        if re.search(r'\b(game|player|coach|team|season|league|championship|tournament|match|nba|nfl)\b', t):
            return ABSTAIN
        return 0
    return ABSTAIN

def lf_world_leaders_diplomacy(text):
    import re
    t = text.lower()
    leader = re.search(r'\b(president|prime minister|premier|chancellor|king|leader|dictator|foreign minister|secretary of state|ambassador)\b', t)
    geo = re.search(r'\b(north korea|south korea|korea|kim|trump|xi jinping|china|russia|ukraine|iran|iraq|syria|israel|palestine|afghanistan|pakistan|india|turkey|venezuela|myanmar|brazil|mexico|japan|britain|europe|asia|africa|middle east|united nations|nato|summit|sanctions|nuclear|treaty|diplomatic|embassy|foreign policy|peace talks)\b', t)
    if leader and geo:
        if re.search(r'\b(company|corporate|stock|shares|market|earnings|tax|business|economy|jobs|nba|nfl|game|coach)\b', t):
            return ABSTAIN
        return 0
    return ABSTAIN

def lf_business_consumer_market(text):
    import re
    t = text.lower()
    terms = r'\b(company|companies|corporate|business|industry|customers|customer|consumers|consumer|marketing|advertising|brand|retail|sales|revenue|profit|tax|taxes|insurance|landlord|landlords|tenant|tenants|rent|mortgage|loan|loans|recall|lawsuit|fined|regulation|union|wages|workers|hiring|jobs|economy|merger|acquisition|investor)\b'
    hits = set(re.findall(terms, t))
    if len(hits) >= 2:
        if re.search(r'\b(game|player|coach|team|season|championship|tournament|nba|nfl|killed|authorities|troops|militant|president)\b', t):
            return ABSTAIN
        if re.search(r'\b(kindle|device|software|app|apps|smartphone|battery|gadget|e-reader|scientists?|research|study|discovered)\b', t):
            return ABSTAIN
        return 2
    return ABSTAIN

def lf_business_workplace_advice(text):
    import re
    t = text.lower()
    terms = r'\b(manager|managers|boss|bosses|employee|employees|coworker|coworkers|workplace|interview|resume|hiring|career|promotion|salary|negotiate|deadline|deadlines|client|clients|productivity|productive|leadership|colleague|colleagues|feedback|mentor|networking|work-life|conference|conferences|goals|professional development)\b'
    hits = set(re.findall(terms, t))
    if len(hits) >= 2:
        if re.search(r'\b(game|coach|player|season|championship|president|minister|killed|troops|election|touchdown)\b', t):
            return ABSTAIN
        return 2
    return ABSTAIN

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_tech_platform_and_science, lf_business_labor_market_lex, lf_world_geopolitical_events, lf_world_authority_unrest, lf_business_founder_profile, lf_sports_star_highlight, lf_world_incident_authority, lf_world_leaders_diplomacy, lf_business_consumer_market, lf_business_workplace_advice]
