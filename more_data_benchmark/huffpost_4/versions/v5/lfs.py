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
    import re
    low = text.lower()
    m = re.search(r'\b(?:football|soccer|baseball|basketball|tennis|hockey|quarterbacks?|goalkeepers?|touchdowns?|home runs?)\b', low)
    if not m:
        return -1
    biz = len(re.findall(r'\b(?:business|companies?|company|ceo|market|markets|economy|economic|investment|investments?|investors?|stocks?|shares|revenue|profits?|sales|davos|climate|energy|servers?|data|jobs?|workers?|wages?|startups?)\b', low))
    sci = len(re.findall(r'\b(?:researchers?|scientists?|genes?|genetic|concussions?|study|studies|brains?|software|technology|digital|computers?)\b', low))
    strong = re.search(r'\b(?:quarterbacks?|goalkeepers?|touchdowns?|home runs?|scored?|scoring|playoffs?|championship|tournament|coach|roster|teams?|players?|athletes?|matches?)\b', low)
    if biz >= 2 or sci >= 2:
        return -1
    if (biz >= 1 or sci >= 1) and not strong:
        return -1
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
    import re
    low = text.lower()
    conflict = ['terrorism', 'terrorist', 'terrorists', 'terror attack', 'suicide bombing', 'gunmen', 'militants', 'extremists', 'insurgents', 'rohingya', 'refugees', 'refugee', 'ceasefire', 'airstrike', 'airstrikes', 'protesters', 'demonstrators', 'protests', 'human rights', 'kidnapped', 'abducted', 'military coup', 'government forces', 'north korea', 'myanmar', 'nuclear', 'rebels', 'militia', 'troops', 'missile', 'missiles', 'crackdown', 'massacre', 'genocide', 'atrocities', 'humanitarian', 'famine', 'displaced', 'invasion', 'sanctions']
    health = ['outbreak', 'outbreaks', 'epidemic', 'pandemic', 'quarantine', 'cholera', 'ebola', 'measles', 'malaria']
    support = ['killed', 'dies', 'died', 'death', 'deaths', 'police', 'authorities', 'officials', 'court', 'trial', 'investigation', 'government', 'president', 'minister', 'border', 'war', 'conflict', 'violence', 'crisis', 'health', 'attack', 'attacks', 'armed', 'claimed', 'journalist', 'activists', 'witnesses', 'cases', 'disease', 'virus', 'detained', 'jailed', 'sentenced', 'rape', 'raped', 'prison', 'soldiers', 'embassy', 'parliament', 'election']
    c = 0
    for w in conflict:
        if re.search(r'\b' + re.escape(w) + r'\b', low):
            c += 1
    h = 0
    for w in health:
        if re.search(r'\b' + re.escape(w) + r'\b', low):
            h += 1
    s = 0
    for w in support:
        if re.search(r'\b' + re.escape(w) + r'\b', low):
            s += 1
    if c == 0 and h == 0:
        return -1
    if c == 0:
        if re.search(r'\b(?:researchers?|scientists?|study|studies|journal|published|professors?|experts?)\b', low):
            return -1
        if re.search(r'\b(?:company|companies|customers|sales|revenue|profit|profits|stocks|shares|brand|restaurant|chain|menu|investors|market|business|ceo|earnings)\b', low):
            return -1
        if re.search(r'\b(?:nba|nfl|mlb|nhl|coach|players?|games?|season|league|teams?|olympics?|playoffs|championship|football|basketball|baseball|hockey|soccer|roster|athletes?)\b', low):
            return -1
    if c * 2 + h * 2 + s >= 3:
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



def lf_world_foreign_incident(text):
    import re
    t = text.lower()
    geo = re.compile(r"\b(syria|syrian|russia|russian|israel|israeli|india|indian|britain|british|france|french|germany|german|turkey|turkish|iraq|iran|afghanistan|pakistan|china|chinese|japan|japanese|london|paris|moscow|beijing|jerusalem|gaza|mosque|embassy|border|refugees?|migrants?)\b")
    if not geo.search(t):
        if "united nations" not in t and "european union" not in t:
            return -1
    inc = re.compile(r"\b(killed|wounded|shooting|gunman|attack|blast|bomb|explosion|airstrike|troops|military|authorities|officials|detained|arrested|hostage|crisis|died|missing|accused|sanctions|ceasefire|clashes|violence)\b")
    if inc.search(t) or "police said" in t or "security forces" in t:
        return 0
    return -1

def lf_sports_video_narrative(text):
    import re
    t = text.lower()
    has_video = bool(re.search(r"\b(video|watch|highlights?|reel|clips?)\b", t))
    sport_words = ["dunk", "touchdown", "home run", "playoff", "playoffs", "rookie", "victory", "comeback", "undefeated", "championship", "match", "tournament", "medal", "olympic", "athlete", "athletes", "roster", "game 7", "slam", "buzzer", "coach", "fans", "injury", "trade"]
    strong = ["dunk", "touchdown", "home run", "playoff", "playoffs", "rookie", "championship", "comeback", "undefeated", "roster", "medal", "olympic", "athlete", "athletes", "coach", "fans", "game 7", "buzzer", "slam"]
    hits = 0
    for w in sport_words:
        if w in t:
            hits += 1
    strong_hit = False
    for w in strong:
        if w in t:
            strong_hit = True
            break
    if has_video and hits >= 1:
        return 1
    if hits >= 2 and strong_hit:
        return 1
    return -1

def lf_business_tax_econ_lex(text):
    import re
    t = text.lower()
    pat = re.compile(r"\b(tax|taxes|taxpayer|taxpayers|taxed|corporate|industry|industries|consumer|consumers|inflation|wages|income|debt|loans?|mortgages?|credit|recession|unemployment|tariffs?|deficit|pension|pensions|economy|economic)\b")
    hits = set(pat.findall(t))
    if len(hits) >= 2:
        return 2
    return -1

def lf_business_small_ops_lex(text):
    t = text.lower()
    cues = ["small business", "my business", "your business", "startup", "start-up", "startups", "clients", "customers", "revenue", "profit", "profits", "sales", "invoice", "freelance", "hiring", "employees", "work-life", "work life", "burnout", "side hustle", "payroll", "cash flow", "business plan", "suppliers", "workplace", "coworkers", "productivity", "deadlines", "meetings"]
    hits = 0
    for w in cues:
        if w in t:
            hits += 1
    if hits >= 2:
        return 2
    return -1



def lf_world_institutions_crisis_lex(text):
    import re
    t = text.lower()
    strong = ["pope", "vatican", "cathedral", "prime minister", "parliament", "ministry", "foreign minister", "embassy", "united nations", "summit", "sanctions", "treaty", "humanitarian", "earthquake", "cyclone", "wildfire", "death toll", "airstrike", "ceasefire", "refugee", "troops", "military", "diplomat", "european union", "foreign policy", "global reputation"]
    general = ["president", "government", "authorities", "nation", "international", "country", "killed", "election", "party", "leader", "world", "global", "trump", "russia", "india", "mexico", "france", "britain"]
    s = 0
    g = 0
    for w in strong:
        if w in t:
            s += 1
    for w in general:
        if re.search(r"\b" + w + r"\b", t):
            g += 1
    if s >= 2 or (s == 1 and g >= 1) or (s == 0 and g >= 4):
        return 0
    return ABSTAIN

def lf_sports_season_roster_lex(text):
    import re
    t = text.lower()
    strong = ["playoff", "roster", "teammate", "free agent", "rookie", "halftime", "scoreboard", "offseason", "hat trick", "championship", "tournament", "game-winning", "coach", "touchdown", "rebound", "goalkeeper", "nba", "nfl", "nhl", "slam dunk", "highlight reel", "dunk"]
    weak = ["season", "team", "player", "game", "goals", "fans", "draft", "injury", "debut", "league", "scored", "video", "watch", "sports"]
    s = 0
    w = 0
    for term in strong:
        if re.search(r"\b" + term + r"\b", t):
            s += 1
    for term in weak:
        if re.search(r"\b" + term + r"\b", t):
            w += 1
    if s >= 1 and w >= 1:
        return 1
    if s >= 2:
        return 1
    return ABSTAIN

def lf_business_career_advice_lex(text):
    t = text.lower()
    terms = ["resume", "cover letter", "job interview", "internship", "networking", "mentor", "promotion", "salary", "negotiat", "workplace", "work-life", "recruiter", "career", "colleague", "job search", "performance review", "freelanc", "hiring manager", "office culture", "corporate culture", "professional development", "productivity", "boss"]
    hits = 0
    for w in terms:
        if w in t:
            hits += 1
    if hits >= 2:
        return 2
    return ABSTAIN

def lf_business_money_consumer_lex(text):
    import re
    t = text.lower()
    terms = ["credit card", "debt", "savings", "budget", "mortgage", "student loan", "retirement", "insurance", "investing", "pension", "cost of living", "expenses", "utility bill", "bank account", "financial planning", "interest rate", "tax refund", "paycheck"]
    hits = 0
    for w in terms:
        if w in t:
            hits += 1
    if re.search(r"\brent\b", t):
        hits += 1
    if re.search(r"\bloan\b", t):
        hits += 1
    if hits >= 2:
        return 2
    return ABSTAIN

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_tech_platform_research_lex, lf_world_geopolitics_lex, lf_business_workforce_lex, lf_world_justice_protest_lex, lf_business_founder_profile, lf_world_foreign_incident, lf_sports_video_narrative, lf_business_tax_econ_lex, lf_business_small_ops_lex, lf_world_institutions_crisis_lex, lf_sports_season_roster_lex, lf_business_career_advice_lex, lf_business_money_consumer_lex]
