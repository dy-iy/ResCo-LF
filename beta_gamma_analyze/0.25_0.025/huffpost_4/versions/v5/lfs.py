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
    t = text.lower()
    if not re.search(r"\b(?:football|soccer|baseball|basketball|tennis|hockey|quarterbacks?|goalkeepers?|touchdowns?|home runs?)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:business|companies|company|economy|economic|market|financial|investment|data|servers|climate|davos|space|election|presidential|president|government|parliament|politics|political|holiday|thanksgiving|social media|platforms?|technology|digital|online|science|scientists?|research|study)\b", t) and not re.search(r"\b(?:team|teams|player|players|coach|league|match|tournament|championship|club|season|scored|defeated|victory|cup|olympics?)\b", t):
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




def lf_scitech_platform_science(text):
    import re
    t = text.lower()
    plat = set(re.findall(r"facebook|google|twitter|youtube|instagram|snapchat|netflix|reddit|tiktok|whatsapp|linkedin|social media|social network|apple (?:inc|watch|tv|music|pay)|app store", t))
    tech = set(re.findall(r"internet|online|apps?\b|software|cyber\w*|privacy|data breach|algorithm|artificial intelligence|\bai\b|robots?|digital|hackers?|encryption|website|smartphone|silicon valley", t))
    if len(plat) >= 2:
        return 3
    if plat and (tech or re.search(r"users?|data|posts?|platform|company|firm|stock|shares|ipo", t)):
        return 3
    if len(tech) >= 2:
        return 3
    sci = set(re.findall(r"\bbrain\b|ancient|humans\b|species|evolution|\bdna\b|\bgenes\b|genome|fossils?|bacteria|virus\w*|vaccines?|\bcells?\b|neuroscience|universe|planet|\bearth\b|physics|chemistry|biology|archaeolog\w*|museum|artifacts?|nasa|telescope|asteroid|galaxy|dinosaurs?|\bmedical\b|medicine|disease|\bmeds\b|\bpain\b", t))
    if re.search(r"\d[\d,]*\s*(?:million\s+)?years ago", t):
        sci.add("yearsago")
    study = bool(re.search(r"\bstud(?:y|ies)\b|scientists?|\bscience\b|discover\w+|new research", t))
    if study and len(sci) >= 1:
        return 3
    if len(sci) >= 2:
        return 3
    return -1

def lf_world_unrest_rights(text):
    import re
    t = text.lower()
    strong = set(re.findall(r"protesters?|protests?|rohingya|myanmar|crackdown|refugees?|human rights|authorities|arrested|curfew|martial law|militants?|rebels?|insurgents?|terrorist", t))
    harm = set(re.findall(r"\bkilled\b|murder\w*|massacre|slain|shooting|bombing|airstrike|attack\w*|violence|deaths?|corpses?", t))
    if len(strong) >= 2:
        return 0
    if strong and harm:
        return 0
    if re.search(r"protests? (erupt|break)|ousted|ruling party|junta|impeach", t):
        return 0
    return -1

def lf_world_korea_peninsula(text):
    import re
    t = text.lower()
    korea = re.search(r"north korea|south korea|korean peninsula|kim jong|pyongyang|seoul", t)
    sec = re.search(r"missile|nuclear|ballistic|warhead|weapons? test|sanction|summit|fires|launch|troops|armed forces", t)
    if korea and sec:
        return 0
    if re.search(r"north korea", t) and re.search(r"said|statement|concerning|test|tension", t):
        return 0
    return -1

def lf_business_founder_marketing(text):
    import re
    t = text.lower()
    founder = re.search(r"women in business|in business:|founder|co-founder|founded|startup|start-up|entrepreneur|small business|sole[- ]owner|managing director|launched (?:her|his) (?:own )?(?:company|business|firm|brand|startup)", t)
    biz = set(re.findall(r"marketing|customers?|clients?|brands?|revenue|sales|company|firm|agency|subsidiary|acquisition|advertising|retail|e-commerce|profit|business", t))
    if founder and len(biz) >= 1:
        return 2
    if re.search(r"marketing", t) and len(biz) >= 2:
        return 2
    if re.search(r"women in business|q&a with", t) and re.search(r"business|company|marketing|founder", t):
        return 2
    return -1

def lf_business_jobs_market(text):
    import re
    t = text.lower()
    labor = set(re.findall(r"layoffs?|laying off|jobs? (?:report|cuts?|losses|gains)|cutting [^.]{0,25}jobs|lost jobs|adding jobs|new jobs|hiring|unemploy\w+|workforce|wage\w*|salaries|payrolls?|labor union|union workers|job market|workers|employees", t))
    if len(labor) >= 2:
        return 2
    if labor and re.search(r"wall st|wall street|corporate|companies|company|economy|economic|financial|market", t):
        return 2
    if re.search(r"wall st|wall street", t) and re.search(r"jobs?|companies|economy|market|banks?|stocks?", t):
        return 2
    return -1



def lf_scitech_platform_digital(text):
    import re
    tl = text.lower()
    strong = ["apple", "google", "facebook", "microsoft", "amazon", "twitter", "youtube", "netflix", "android", "ios", "software", "internet", "online", "digital", "website", "websites", "smartphone", "smartphones", "tablet", "tablets", "laptop", "laptops", "computer", "computers", "phone", "phones", "mobile", "cloud", "algorithm", "algorithms", "artificial intelligence", "virtual reality", "robot", "robots", "gadget", "gadgets", "browser", "social media", "cybersecurity", "hacker", "hackers", "encryption", "ipad", "macbook", "tech", "technology", "technologies", "device", "devices", "app", "apps", "platform", "streaming"]
    support = ["data", "network", "networks", "screen", "camera", "web", "startup", "startups", "research", "scientific", "study", "innovation", "video game", "software update", "operating system"]
    sh = sum(1 for t in strong if re.search(r"\b" + re.escape(t) + r"\b", tl))
    sup = sum(1 for t in support if re.search(r"\b" + re.escape(t) + r"\b", tl))
    if sh >= 2 or (sh >= 1 and sup >= 2):
        return 3
    return -1

def lf_business_labor_wages(text):
    tl = text.lower()
    core = ["minimum wage", "wage", "worker", "labor union", "union", "paycheck", "hourly", "part-time", "full-time", "fast-food", "fast food", "workforce", "employer", "employee", "layoff", "hiring", "strike", "overtime", "sick leave", "paid leave", "labor"]
    support = ["jobs", "job", "pay", "income", "salary", "work", "rights"]
    ch = sum(1 for t in core if t in tl)
    sh = sum(1 for t in support if t in tl)
    if ch >= 2 or (ch >= 1 and sh >= 2):
        return 2
    return -1

def lf_world_disaster_wire(text):
    import re
    tl = text.lower()
    disaster = ["killed", "kills", "died", "dies", "dead", "injured", "missing", "rescue", "rescued", "victim", "victims", "casualties", "casualty", "displaced", "evacuated", "evacuation", "capsized", "capsizes", "capsize", "crash", "crashed", "wreck", "storm", "flood", "floods", "wildfire", "blaze", "flames", "engulfed", "quake", "earthquake", "cyclone", "hurricane", "landslide", "avalanche", "explosion", "mudslide", "tsunami", "ferry", "collapsed", "collapse", "derailed", "emergency"]
    official = ["officials", "official", "authorities", "police", "government", "president", "minister", "said", "according to", "spokesman", "spokeswoman", "rescue team", "emergency services"]
    dh = sum(1 for t in disaster if re.search(r"\b" + re.escape(t) + r"\b", tl))
    oh = sum(1 for t in official if re.search(r"\b" + re.escape(t) + r"\b", tl))
    if (dh >= 2 and oh >= 1) or dh >= 3:
        return 0
    return -1

def lf_business_personal_finance(text):
    import re
    tl = text.lower()
    strong = ["credit card debt", "debt", "debts", "loan", "loans", "mortgage", "mortgages", "savings", "retirement", "insurance", "budget", "rent", "student loan", "student loans", "tuition", "bank account", "personal finance", "investing", "wealth", "paycheck", "interest rate", "cost of living", "minimum payment"]
    support = ["credit card", "credit cards", "credit", "income", "salary", "spending", "money", "bill", "bills", "tax", "taxes", "consumer", "consumers", "financial", "bank", "banking", "save"]
    sh = sum(1 for t in strong if re.search(r"\b" + re.escape(t) + r"\b", tl))
    sup = sum(1 for t in support if re.search(r"\b" + re.escape(t) + r"\b", tl))
    if sh >= 2 or (sh >= 1 and sup >= 1):
        return 2
    return -1



def lf_world_foreign_geography(text):
    import re
    t = text.lower()
    pat = r"\b(iran|iraq|syria|russia|russian|ukraine|china|chinese|korea|korean|israel|israeli|gaza|cuba|venezuela|afghanistan|pakistan|turkey|haiti|egypt|libya|yemen|myanmar|taiwan|japan|germany|france|britain|british|canada|mexico|brazil|india|nigeria|kenya|philippines|indonesia|saudi|qatar|lebanon|jordan|greece|italy|spain|poland|european|africa|asia)\b"
    found = set()
    for m in re.findall(pat, t):
        found.add(m)
    if len(found) < 2:
        return -1
    biz = ["tariff", "stock", "earnings", "shareholders", "quarterly", "ipo", "ceo", "profit",
           "revenue", "supply chain", "investors", "acquisition", "bank of", "financial", "oil prices",
           "jobs", "economy", "business", "corporate", "startup"]
    for w in biz:
        if w in t:
            return -1
    return 0

def lf_biz_workplace_career(text):
    import re
    t = text.lower()
    core = ["workplace", "career", "employee", "manager", "boss", "colleague", "coworker",
            "hiring", "recruit", "productivity", "leadership", "entrepreneur", "startup",
            "job interview", "internship", "work-life", "promotion", "mentor", "teamwork",
            "office", "corporate culture", "habits of", "mistakes"]
    hits = 0
    for w in core:
        if w in t:
            hits += 1
    sports = ["touchdown", "quarterback", "playoff", "nba", "nfl", "coach", "roster", "dunk"]
    for w in sports:
        if w in t:
            return -1
    science = ["nasa", "species", "asteroid", "quantum", "study finds", "scientists"]
    for w in science:
        if w in t:
            return -1
    if hits >= 2:
        return 2
    if hits == 1 and re.search(r"\b\d+\s+(habits|mistakes|ways|things|tips|challenges|secrets|rules)\b", t):
        return 2
    if hits == 1 and ("workplace" in t or "career" in t or "boss" in t or "employee" in t or "manager" in t):
        return 2
    return -1

def lf_scitech_nature_research(text):
    import re
    t = text.lower()
    sci = ["study", "studies", "scientists", "researchers", "discover", "discovered", "dinosaur",
           "dna", "genome", "biologist", "evolution", "astronomers", "nasa", "telescope",
           "quantum", "laboratory", "experiment", "journal", "scientific", "anatomy", "brain",
           "microbe", "bacteria", "virus", "evidence", "suggests", "according to a study", "new research"]
    s = 0
    for w in sci:
        if w in t:
            s += 1
    npat = r"\b(animals?|insects?|birds?|spiders?|snakes?|fish|whales?|sharks?|apes?|monkeys?|cats?|dogs?|frogs?|turtles?|bees?|caterpillars?|fossils?|dinosaurs?|plants?|trees?|wildlife|habitat|species|extinct|ocean|climate)\b"
    n = len(re.findall(npat, t))
    if s >= 1 and n >= 1:
        return 3
    if s >= 2:
        return 3
    return -1

def lf_biz_trade_policy(text):
    import re
    t = text.lower()
    terms = ["tariff", "trade deal", "trade war", "trade agreement", "exports", "imports",
             "tax cut", "tax plan", "fiscal", "stimulus", "subsidies", "subsidy", "recession",
             "inflation", "central bank", "interest rate", "gdp", "unemployment", "minimum wage",
             "supply chain", "deregulation", "corporate tax", "nafta", "oil prices", "deficit",
             "pension", "gig economy", "small business", "labor market", "wage growth",
             "economic growth", "free trade", "protectionism", "trillion", "bond"]
    hits = 0
    for w in terms:
        if w in t:
            hits += 1
    if hits >= 2:
        return 2
    if hits == 1 and re.search(r"\b(econom\w+|business\w*|market\w*|financial|industry|corporate|trade|spending)\b", t):
        return 2
    return -1

def lf_world_leader_attack(text):
    import re
    t = text.lower()
    leaders = ["president", "prime minister", "premier", "chancellor", "parliament", "regime",
               "government", "monarch", "dictator", "junta", "minister", "royal"]
    has_leader = False
    for w in leaders:
        if w in t:
            has_leader = True
            break
    if not has_leader:
        return -1
    violence = ["killed", "killings", "assassinat", "shooting", "shot dead", "bombing", "bomb",
                "deadly", "coup", "ousted", "overthrown", "militant", "insurgent", "troops",
                "military", "uprising", "crackdown", "hostage", "ambush", "blast", "massacre",
                "wounded", "airstrike", "gunmen", "siege", "offensive"]
    vh = 0
    for w in violence:
        if w in t:
            vh += 1
    if vh >= 2:
        return 0
    if vh == 1:
        if re.search(r"\b(iran|iraq|syria|russia|ukraine|china|korea|israel|gaza|afghanistan|venezuela|turkey|haiti|egypt|libya|yemen|myanmar|pakistan|taiwan|france|germany|britain|saudi|lebanon|sudan|ethiopia|mali)\b", t):
            return 0
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_scitech_platform_science, lf_world_unrest_rights, lf_world_korea_peninsula, lf_business_founder_marketing, lf_business_jobs_market, lf_scitech_platform_digital, lf_business_labor_wages, lf_world_disaster_wire, lf_business_personal_finance, lf_world_foreign_geography, lf_biz_workplace_career, lf_scitech_nature_research, lf_biz_trade_policy, lf_world_leader_attack]
