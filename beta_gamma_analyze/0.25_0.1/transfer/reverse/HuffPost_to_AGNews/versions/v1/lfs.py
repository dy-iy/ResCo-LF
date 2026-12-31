"""HuffPost 四分类初始规则。国际、体育、商业、科技分别为 0、1、2、3。"""

ABSTAIN = -1


def lf_world_diplomacy(text):
    """政府首脑、国际组织和外交活动，排除财经/体育主语境。"""
    import re

    t = text.lower()
    if not re.search(r"\b(?:prime minister|foreign minister|parliament|presidential election|united nations|ambassadors?|diplomats?|peace talks)\b", t):
        return ABSTAIN
    econ = re.findall(r"\b(?:bailout|budget|tax(?:es)?|tax cuts?|euro|euro-?zone|eu|imf|ecb|econom\w*|economic|markets?|debt|deficit|recession|hiring|jobs?|investment|net worth|expensive|stocks?|banks?|currency|trade|gdp|revenue|profits?)\b", t)
    if len(set(econ)) >= 2:
        return ABSTAIN
    sports = re.search(r"\b(?:olympics?|world cup|super bowl|nba|nfl|mlb|nhl|football|soccer|basketball|athlete|coach)\b", t)
    if sports and not re.search(r"\b(?:election\w*|diplomat\w*|foreign minister|united nations|peace talks|treaty|embassy)\b", t):
        return ABSTAIN
    if re.search(r"\bambassador", t) and not re.search(r"\b(?:united nations|nation|country|diplomat|embassy|foreign|treaty)\b", t):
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




def lf_business_enterprise_lex(text):
    import re
    t = text.lower()
    strong = ["women in business", "in business:", "small business", "small-business", "business owner", "startup", "start-up", "entrepreneur", "wall st", "wall street", "job cuts", "layoffs", "federal reserve", "interest rate", "stock market", "shareholders", "earnings report", "venture capital", "private equity", "supply chain", "chief marketing", "co-founded"]
    medium = ["business", "company", "companies", "corporate", "corporation", "firm", "firms", "revenue", "profit", "investors", "investment", "merger", "acquisition", "workforce", "economy", "economic", "recession", "inflation", "taxes", "tax", "tariff", "banking", "banks", "retail", "sales", "customers", "consumers", "marketing", "employees", "workers", "wages", "salary", "founder", "hiring", "jobs", "pension", "manufacturers", "industries", "commerce", "advertising", "brands", "quarterly"]
    s = sum(1 for w in strong if w in t)
    m = sum(1 for w in medium if w in t)
    if s >= 1:
        return 2
    if m >= 2:
        return 2
    return -1

def lf_world_crossborder_lex(text):
    import re
    t = " " + text.lower() + " "
    geo = ["north korea", "south korea", "pyongyang", "myanmar", "rohingya", "syria", "afghanistan", "iraq", "iran", "israel", "palestine", "gaza", "venezuela", "russia", "ukraine", "china", "beijing", "brexit", "european union", "nato", "united nations", "saudi", "yemen", "turkey", "pakistan", "india", "nigeria", "kenya", "mexico", "cuba", "kashmir", "catalonia", "zimbabwe", "sudan", "libya", "somalia", "bangladesh", "sri lanka", "philippines", "indonesia", "egypt", "taliban", "isis"]
    gov = ["missile", "nuclear", "sanction", "summit", "treaty", "diplomat", "foreign minister", "military", "troops", "airstrike", "ceasefire", "rebel", "militant", "protesters", "authorities", "officials", "parliament", "coup", "border", "refugee", "asylum", "killed", "human rights", "embassy", "state media", "presidential", "prime minister"]
    g = sum(1 for w in geo if w in t)
    c = sum(1 for w in gov if w in t)
    if g >= 1 and c >= 1:
        return 0
    return -1

def lf_tech_science_lex(text):
    import re
    t = text.lower()
    if re.search(r"\b(facebook|google|apple|microsoft|samsung|intel|twitter|youtube|netflix|uber|snapchat|instagram)\b", t) and re.search(r"\b(app|apps|software|update|device|devices|operating system|users|platform|algorithm|smartphone|privacy|digital|online|internet|features|screen|battery|camera)\b", t):
        return 3
    if re.search(r"\b(social media|smartphone|software|algorithm|artificial intelligence|cybersecurity|data breach|virtual reality|self-driving|machine learning|silicon valley|digital privacy|tech company|tech companies|computer security|online privacy)\b", t):
        return 3
    sci_strong = ["study finds", "scientists", "nasa", "exoplanet", "fossil", "archaeolog", "genome", "quantum", "neuroscience", "brain activity", "species", "asteroid", "telescope", "spacecraft", "satellite", "experiment", "theory of"]
    sci_medium = ["science", "study", "research", "space", "ancient", "planet", "galaxy", "humans", "earth", "climate", "discovery", "brain", "medical", "medicine", "vaccine", "evolution", "dna", "biology", "physics", "chemistry", "universe", "microbe", "bacteria", "skeleton", "museum"]
    s = sum(1 for w in sci_strong if w in t)
    m = sum(1 for w in sci_medium if w in t)
    if s >= 1 and m >= 1:
        return 3
    if m >= 2:
        return 3
    return -1

def lf_world_rights_crisis(text):
    import re
    t = text.lower()
    strong = re.search(r"\b(rohingya|myanmar|north korea|islamic state|isis|taliban|boko haram|al-qaeda|kurdish|kashmir|gaza strip|west bank|united nations|nato|european union|amnesty international|human rights watch)\b", t)
    terms = ["protesters", "protests", "human rights", "activists", "refugees", "refugee", "migrants", "asylum", "detained", "crackdown", "abuses", "terrorism", "terrorist", "extremists", "militants", "insurgents", "civilians", "peace talks", "ceasefire", "regime", "opposition", "dissident", "sanctions", "embassy", "airstrikes", "war crimes", "ethnic", "minority", "borders", "radicalized", "hostages", "siege"]
    hits = sum(1 for w in terms if w in t)
    if strong is not None and hits >= 1:
        return 0
    if hits >= 2:
        return 0
    return -1



def lf_tech_platform_privacy_lex(text):
    import re
    t = text.lower()
    if re.search(r"\b(game|team|player|coach|championship|tournament|league|stock|stocks|shares|earnings|revenue|profit|merger|acquisition|ipo|bank|banks)\b", t):
        return -1
    platforms = ["facebook", "google", "twitter", "microsoft", "snapchat", "instagram", "youtube", "cambridge analytica", "social media", "social network"]
    if any(p in t for p in platforms):
        return 3
    if "apple" in t and any(c in t for c in ["data", "privacy", "software", "app", "online", "internet", "device", "security", "users", "technology", "tech", "digital", "computer"]):
        return 3
    strong = ["privacy", "cybersecurity", "cyberattack", "cyber", "hacking", "hacked", "hacker", "algorithm", "algorithms", "artificial intelligence", "machine learning", "encryption", "data breach", "personal data", "user data", "digital privacy", "online security"]
    context = ["data", "users", "online", "internet", "technology", "tech", "digital", "security", "website", "site", "app", "software", "device", "screen", "account", "content", "platform", "email", "web"]
    sh = sum(1 for w in strong if w in t)
    ch = sum(1 for w in context if re.search(r"\b" + w + r"\b", t) or w in t)
    if sh >= 1 and ch >= 1:
        return 3
    if sh >= 2:
        return 3
    return -1

def lf_world_foreign_leader(text):
    import re
    t = text.lower()
    exclude = r"\b(game|team|player|coach|championship|stock|market|shares|earnings|revenue|profit|startup|software|app|device|celebrity|movie)\b"
    if re.search(exclude, t):
        return -1
    strong = ["north korea", "south korea", "kim jong", "pyongyang", "seoul", "macron", "merkel", "putin", "kremlin", "xi jinping", "netanyahu", "erdogan", "assad", "trudeau", "foreign minister", "prime minister", "united nations", "nato", "european union", "brexit", "korean peninsula", "leader kim"]
    if any(p in t for p in strong):
        return 0
    countries = ["france", "french", "britain", "british", "london", "paris", "germany", "russia", "moscow", "china", "chinese", "japan", "japanese", "india", "israel", "gaza", "palestinian", "syria", "iran", "tehran", "turkey", "mexico", "canada", "europe", "european"]
    country_hits = sum(1 for c in countries if re.search(r"\b" + c + r"\b", t))
    politics = r"\b(president|minister|leader|election|vote|government|official|officials|summit|talks|visit|diplomat|diplomatic|parliament|sanctions|treaty|border|policy|crisis|coup|protest|rights|refugee|refugees)\b"
    if country_hits >= 2 and re.search(politics, t):
        return 0
    if country_hits >= 1 and re.search(politics, t) and re.search(r"\b(said|says|told|announced|met|visit|summit|election|protest|killed|attack|arrested)\b", t):
        return 0
    return -1

def lf_business_workplace_lex(text):
    import re
    t = text.lower()
    if re.search(r"\b(game|team|player|coach|championship|tournament|league|touchdown|dunk|home run|playoffs|season)\b", t):
        return -1
    if re.search(r"\b(facebook|google|apple|software|app|device|algorithm|cyber|smartphone|internet|online)\b", t) and not re.search(r"\b(boss|manager|employee|workplace|career|job|colleague|productivity)\b", t):
        return -1
    terms = ["boss", "manager", "managers", "management", "employee", "employees", "workplace", "career", "job", "jobs", "interview", "resume", "hiring", "fired", "salary", "promotion", "colleague", "colleagues", "coworker", "coworkers", "productivity", "deadline", "conference", "conferences", "networking", "mentor", "leadership", "professional", "clients", "work-life", "work life", "office politics", "teamwork", "supervisor", "supervisors", "work from home", "burnout", "negotiate", "negotiation"]
    hits = sum(1 for w in terms if re.search(r"\b" + w + r"\b", t) or w in t)
    if hits >= 2:
        return 2
    advice = r"\b(how to|tips|guide|advice|ways|steps|deal with|should|don't|avoid|strategy|strategies|secrets)\b"
    if hits >= 1 and re.search(advice, t):
        return 2
    return -1

def lf_world_governance_lex(text):
    import re
    t = text.lower()
    if re.search(r"\b(game|team|player|coach|championship|tournament|league|stock|stocks|shares|earnings|revenue|profit|startup|software|app|device|movie|celebrity)\b", t):
        return -1
    gov = ["government", "president", "prime minister", "minister", "parliament", "congress", "senate", "election", "vote", "voters", "campaign", "opposition", "coalition", "policy", "law", "court", "judge", "constitution", "reform", "sanctions", "treaty", "diplomat", "official", "officials", "authorities", "police", "rights", "protest", "protesters", "demonstration", "refugees", "citizens", "ban", "arrested", "crisis", "rally", "strike"]
    action = ["election", "vote", "protest", "court", "judge", "arrested", "ban", "law", "sanctions", "reform", "crisis", "rights", "parliament", "government", "president", "minister", "demonstration", "rally"]
    gh = sum(1 for w in gov if re.search(r"\b" + w + r"\b", t) or w in t)
    ah = sum(1 for w in action if re.search(r"\b" + w + r"\b", t) or w in t)
    if gh >= 3 and ah >= 1:
        return 0
    if re.search(r"\b(election|parliament|protest|protesters|sanctions|coup|refugee|refugees|constitution)\b", t) and gh >= 2:
        return 0
    return -1

def lf_world_incident_lex(text):
    import re
    t = text.lower()
    sports = r"\b(game|games|team|teams|player|players|coach|championship|tournament|league|touchdown|dunk|home run|playoffs|season|match)\b"
    if re.search(sports, t):
        return -1
    biz = r"\b(stock|stocks|market|markets|shares|earnings|revenue|profit|investor|investors|merger|acquisition|startup|ipo)\b"
    if len(re.findall(biz, t)) >= 2:
        return -1
    incident = r"\b(killed|killing|injured|injuries|dead|died|death|murder|murdered|attack|attacks|attacker|gunmen|shooting|shot|stabbed|stabbing|bombing|bomb|explosion|victims|casualties|assault|arrested|arrest|suspect|wounded|violence)\b"
    authority = r"\b(police|authorities|authority|officials|official|government|ministry|minister|president|court|judge|spokesman|spokeswoman|army|troops|military)\b"
    inc_hits = len(set(re.findall(incident, t)))
    if inc_hits >= 2 and re.search(authority, t):
        return 0
    if re.search(r"\b(killed|injured|dead|died|murder|victims|casualties)\b", t) and re.search(authority, t) and re.search(r"\b(attack|attacks|shooting|stabbing|bombing|murder|incident|blast|explosion)\b", t):
        return 0
    return -1



def lf_world_geo_incident_lex(text):
    import re
    t = text.lower()
    geo = ["russia", "ukraine", "syria", "syrian", "israel", "israeli", "iran", "iranian", "iraq", "afghanistan", "pakistan", "india", "indian", "china", "chinese", "japan", "france", "french", "germany", "german", "britain", "british", "turkey", "turkish", "saudi", "egypt", "nigeria", "ethiopia", "mexico", "canada", "europe", "european", "africa", "african", "asia", "asian", "gaza", "kabul", "tehran", "moscow", "beijing", "london", "paris", "berlin", "rohingya", "myanmar", "venezuela", "colombia", "brazil", "yemen", "lebanon", "palestinian", "palestinians"]
    incident = ["authorities", "officials", "government", "ministry", "minister", "military", "troops", "army", "police", "killed", "died", "dead", "deaths", "injured", "wounded", "attack", "attacks", "blast", "explosion", "airstrike", "airstrikes", "missile", "missiles", "protest", "protests", "election", "elections", "coup", "sanctions", "treaty", "summit", "talks", "refugees", "refugee", "civilians", "soldiers", "forces", "crisis", "aid", "warned", "warns", "denies", "accused", "conflict", "war", "fighting", "violence", "security", "foreign", "diplomatic", "embassy", "ambassador", "united nations", "nato"]
    g = 0
    for term in geo:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            g += 1
    i = 0
    for term in incident:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            i += 1
    if g >= 1 and i >= 2:
        return 0
    if g == 0 and i >= 3:
        if re.search(r'\b(united nations|nato|foreign ministry|foreign minister|embassy|diplomatic)\b', t):
            return 0
    return -1

def lf_scitech_natural_discovery_lex(text):
    import re
    t = text.lower()
    strong = ["fossil", "fossils", "species", "evolution", "dna", "genes", "gene", "cells", "bacteria", "virus", "vaccine", "vaccines", "brain", "neuroscience", "ancient", "archaeologists", "archaeologist", "archaeology", "geologist", "geology", "seismic", "shark", "sharks", "dinosaur", "dinosaurs", "mummy", "tomb", "excavation", "artifact", "artifacts", "telescope", "planet", "planets", "galaxy", "asteroid", "quantum", "physics", "chemistry", "biology", "scientists", "scientific"]
    weak = ["study", "studies", "science", "discovery", "discovered", "museum", "ocean", "wildlife", "space", "mars", "nasa", "moon", "medical", "medicine", "disease", "cancer", "health", "humans", "human", "suggests", "according"]
    s = 0
    for term in strong:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            s += 1
    w = 0
    for term in weak:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            w += 1
    if s >= 2:
        return 3
    if s >= 1 and w >= 1:
        return 3
    return -1

def lf_business_market_industry_lex(text):
    import re
    t = text.lower()
    strong = ["industry", "industries", "sector", "sectors", "market", "markets", "economy", "economic", "trade", "tariff", "tariffs", "import", "imports", "export", "exports", "manufacturing", "factory", "factories", "supply chain", "startup", "startups", "venture capital", "funding", "investor", "investors", "marketing", "advertising", "e-commerce", "franchise", "revenue", "profit", "profits", "earnings", "quarterly"]
    weak = ["corporate", "corporation", "firm", "firms", "brand", "brands", "retail", "retailer", "retailers", "consumer", "consumers", "demand", "supply", "sales", "business", "company", "companies"]
    s = 0
    for term in strong:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            s += 1
    w = 0
    for term in weak:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            w += 1
    sports_ctx = bool(re.search(r'\b(nfl|nba|mlb|nhl|football|basketball|baseball|soccer|hockey|tennis|golf|olympic|olympics|stadium|coach|quarterback|team|teams|league|leagues|club|clubs|player|players|game|games|season|playoff|playoffs|tournament|match|matches|athlete|athletes)\b', t))
    tech_ctx = bool(re.search(r'\b(patent|patents|innovation|innovations|technology|technologies|software|app|apps|internet|digital|robot|robots|rocket|rockets|space|nasa|semiconductor|semiconductors|chip|chips|algorithm|algorithms|crowdsourcing|crowdstorming|invention|inventions)\b', t))
    world_ctx = bool(re.search(r'\b(trade war|trade wars|global economy|world economy|recession|geopolitical|sanctions|diplomatic|diplomacy)\b', t))
    business_core = bool(re.search(r'\b(revenue|revenues|profit|profits|earnings|quarterly|investor|investors|funding|venture capital|industry|industries|sector|sectors|economy|economic|tariff|tariffs|trade|import|imports|export|exports|supply chain|e-commerce|retail|sales|company|companies|firm|firms|corporate|corporation|corporations|consumer|consumers)\b', t))
    if sports_ctx and not business_core:
        return -1
    if tech_ctx and not business_core:
        return -1
    if world_ctx and not re.search(r'\b(company|companies|firm|firms|corporate|corporation|revenue|revenues|profit|profits|earnings|quarterly|investor|investors|funding|venture capital)\b', t):
        return -1
    if s >= 2:
        return 2
    if s >= 1 and w >= 1:
        return 2
    return -1

def lf_business_consumer_money_lex(text):
    import re
    t = text.lower()
    strong = ["price", "prices", "expensive", "cheaper", "cheap", "discount", "discounts", "shoppers", "shopper", "retail", "subscription", "subscriptions", "affordable", "budget", "savings", "purchase", "purchases", "spending", "wages", "wage", "fees", "fee", "bills", "bill", "deal", "deals", "sale", "sales", "refund", "refunds", "coupon", "coupons"]
    weak = ["money", "cost", "costs", "pay", "paid", "store", "stores", "brand", "brands", "buy", "buying", "buyer", "buyers", "customer", "customers", "dollar", "dollars", "consumer", "consumers", "spend", "spent", "save", "saving"]
    s = 0
    for term in strong:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            s += 1
    w = 0
    for term in weak:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            w += 1
    if s >= 1 and (s + w) >= 2:
        return 2
    if s >= 2:
        return 2
    return -1

def lf_business_legal_labor_lex(text):
    import re
    t = text.lower()
    strong = ["lawsuit", "lawsuits", "class action", "class-action", "antitrust", "shareholder", "shareholders", "merger", "mergers", "acquisition", "acquisitions", "fraud", "regulators", "regulator", "regulatory", "compliance", "settlement", "settlements", "labor union", "layoffs", "layoff", "employer", "employers", "employees", "employee", "wages", "wage", "workers"]
    weak = ["investigation", "investigations", "contract", "contracts", "court", "fine", "fined", "penalty", "penalties", "strike", "union", "hiring", "fired", "workplace", "jobs"]
    s = 0
    for term in strong:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            s += 1
    w = 0
    for term in weak:
        if re.search(r'\b' + re.escape(term) + r'\b', t):
            w += 1
    if s >= 2:
        return 2
    if s >= 1 and w >= 1:
        return 2
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_business_enterprise_lex, lf_world_crossborder_lex, lf_tech_science_lex, lf_world_rights_crisis, lf_tech_platform_privacy_lex, lf_world_foreign_leader, lf_business_workplace_lex, lf_world_governance_lex, lf_world_incident_lex, lf_world_geo_incident_lex, lf_scitech_natural_discovery_lex, lf_business_market_industry_lex, lf_business_consumer_money_lex, lf_business_legal_labor_lex]
