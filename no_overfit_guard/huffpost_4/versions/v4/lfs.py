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



def lf_world_intl_actor(text):
    import re
    t = text.lower()
    geo = ["north korea", "south korea", "korea", "syria", "russia", "india", "china", "iran", "iraq", "afghanistan", "pakistan", "israel", "palestine", "ukraine", "turkey", "london", "paris", "germany", "france", "britain", "europe", "japan", "mexico", "canada", "australia", "saudi arabia", "egypt", "nigeria", "kenya", "brazil", "venezuela", "cuba", "vatican", "pope", "united nations", "nato", "european union"]
    gov = ["president", "prime minister", "foreign minister", "government", "officials", "authorities", "diplomat", "diplomats", "embassy", "summit", "sanctions", "treaty", "parliament", "leader", "regime", "refugees", "asylum", "border", "military", "troops", "airstrike", "ceasefire"]
    g = 0
    for w in geo:
        if re.search(r"\b" + w + r"\b", t):
            g += 1
    p = 0
    for w in gov:
        if re.search(r"\b" + w + r"\b", t):
            p += 1
    if g >= 2 or (g >= 1 and p >= 2):
        return 0
    if g >= 1 and p >= 1 and re.search(r"\b(killed|died|arrested|seized|invaded|condemned|protest\w*|crisis|attack|war|peace|election)\b", t):
        return 0
    if "pope" in t and re.search(r"\b(church|catholic|vatican|saint\w*|apology)\b", t):
        return 0
    return -1

def lf_business_labor_work(text):
    import re
    t = text.lower()
    t = t.replace("steve jobs", "")
    labor = ["workers", "worker", "employees", "employee", "jobs", "wages", "wage", "salary", "salaries", "union", "unions", "labor", "unemployment", "hiring", "employer", "employers", "workplace", "workplaces", "full-time", "part-time", "overtime", "workforce", "strike"]
    anch = ["company", "companies", "corporate", "business", "firms", "industry", "management", "boss", "bosses", "restaurant", "retail", "fast-food", "economic", "economy", "pay", "paid", "benefits", "protests"]
    l = 0
    for w in labor:
        if re.search(r"\b" + w + r"\b", t):
            l += 1
    a = 0
    for w in anch:
        if re.search(r"\b" + w + r"\b", t):
            a += 1
    if l >= 2:
        return 2
    if l >= 1 and a >= 1 and re.search(r"\$\d|\b(wage|wages|pay|salary|jobs|workers|employees|unemployment|hiring)\b", t):
        return 2
    return -1

def lf_world_incident_casualty(text):
    import re
    t = text.lower()
    harm = ["killed", "dead", "died", "deaths", "death toll", "victims", "wounded", "injured", "missing", "survivors", "bodies", "massacre", "shooting", "bombing", "blast", "explosion", "crash", "collapsed"]
    civic = ["authorities", "officials", "police said", "government said", "rescue", "emergency", "evacuated", "disaster", "earthquake", "quake", "flood", "landslide", "hurricane", "typhoon", "wildfire", "refugees", "aid", "military", "troops"]
    h = 0
    for w in harm:
        if re.search(r"\b" + w + r"\b", t):
            h += 1
    c = 0
    for w in civic:
        if re.search(r"\b" + w + r"\b", t):
            c += 1
    if h >= 1 and c >= 1:
        return 0
    if h >= 2 and re.search(r"\b(police|official|government|military|rebels|troops|country|city|region)\b", t):
        return 0
    return -1

def lf_scitech_origin_nature(text):
    import re
    t = text.lower()
    sci = ["study", "studies", "research", "researchers", "scientists", "scientist", "discovery", "discovered", "findings", "experiment", "evolution", "evolved", "dna", "fossil", "fossils", "species", "ancient", "archaeologists", "museum", "prehistoric", "insects", "spider", "spiders", "animals", "animal", "brain", "humans", "earth", "planet", "space", "nasa", "telescope", "climate", "ocean", "genetic", "cells", "disease", "vaccine", "universe", "galaxy", "asteroid", "dinosaur", "bones"]
    strong = ["study", "studies", "research", "researchers", "scientists", "discovery", "discovered", "findings", "experiment", "evolution", "evolved", "dna", "fossil", "fossils", "species", "archaeologists", "nasa", "telescope", "universe", "galaxy", "asteroid", "dinosaur", "genetic"]
    s = 0
    for w in sci:
        if re.search(r"\b" + w + r"\b", t):
            s += 1
    st = 0
    for w in strong:
        if re.search(r"\b" + w + r"\b", t):
            st += 1
    if s >= 2 and st >= 1:
        return 3
    if s >= 3 and re.search(r"\b(shows?|suggests?|reveals?|found|new)\b", t):
        return 3
    if "museum" in t and re.search(r"\b(fossils?|ancient|prehistoric|dinosaur|artifacts?|archaeolog\w*|years ago)\b", t):
        return 3
    return -1

def lf_business_money_career(text):
    import re
    t = text.lower()
    money = ["money", "income", "debt", "savings", "retirement", "budget", "spending", "rent", "mortgage", "insurance", "credit", "loan", "loans", "paycheck", "investing", "prices", "cost", "costs", "cheap", "affordable", "bargain", "discount", "salary", "wages", "tax", "taxes", "profit", "profits", "revenue", "revenues", "sales", "shares", "stock", "stocks"]
    career = ["career", "careers", "boss", "hiring", "interview", "resume", "promotion", "work-life", "office", "coworkers", "colleagues", "manager", "management", "entrepreneur", "startup", "startups", "company", "companies", "business", "brand", "customers", "consumer", "consumers", "marketing", "industry", "employees", "workers", "jobs"]
    m = 0
    for w in money:
        if re.search(r"\b" + w + r"\b", t):
            m += 1
    c = 0
    for w in career:
        if re.search(r"\b" + w + r"\b", t):
            c += 1
    if m >= 2:
        return 2
    if m >= 1 and c >= 1 and m + c >= 3:
        return 2
    return -1



def lf_sports_athlete_highlight(text):
    import re
    t = text.lower()
    pat = r"\b(game|games|team|teams|player|players|coach|season|playoff|championship|rookie|dunk|dunks|threes|touchdown|score|scored|win|wins|won|fans|athlete|athletes|basketball|football|tennis|golf|olympic|league|tournament|match|victory|comeback|highlight|highlights)\b"
    stars = r"\b(lebron|curry|warriors|kobe|jordan|serena|cavaliers)\b"
    s = len(re.findall(pat, t))
    st = len(re.findall(stars, t))
    if s >= 2:
        return 1
    if s >= 1 and st >= 1:
        return 1
    if st >= 2:
        return 1
    return -1

def lf_world_country_governance(text):
    import re
    t = text.lower()
    countries = ["china", "chinese", "iran", "iranian", "israel", "israeli", "india", "indian", "brazil", "brazilian", "russia", "russian", "ukraine", "syria", "france", "french", "germany", "german", "britain", "british", "turkey", "pakistan", "afghanistan", "north korea", "south korea", "japan", "mexico", "venezuela", "cuba", "egypt", "nigeria", "iraq", "yemen", "saudi", "canada", "australia", "gaza", "kashmir", "european union", "hong kong", "guangzhou"]
    gov = ["president", "prime minister", "minister", "authorities", "government", "election", "parliament", "court", "military", "police", "killed", "died", "attack", "protest", "rights", "corruption", "arrested", "sentenced", "troops", "rebel", "sanctions", "diplomat", "embassy", "leader", "official", "shutdown"]
    intl = ["international", "global", "foreign", "world", "abroad", "overseas"]
    c = sum(1 for w in countries if w in t)
    g = sum(1 for w in gov if w in t)
    i = sum(1 for w in intl if w in t)
    if c >= 1 and g >= 2:
        return 0
    if c >= 1 and i >= 1 and g >= 1:
        return 0
    if i >= 2 and g >= 1:
        return 0
    return -1

def lf_scitech_science_discovery(text):
    import re
    t = text.lower()
    science = ["study", "scientists", "research", "discovered", "discovery", "theory", "ancient", "fossil", "species", "brain", "earth", "space", "mars", "planet", "galaxy", "asteroid", "orbiter", "crater", "climate", "evolution", "universe", "biology", "genetic", "astronomers", "nasa", "telescope", "moon", "ocean"]
    tech = ["facebook", "google", "apple", "microsoft", "internet", "online", "digital", "cyber", "data", "device", "algorithm", "robot", "computer", "phone", "social media", "network"]
    s = sum(1 for w in science if w in t)
    te = sum(1 for w in tech if w in t)
    if s >= 2:
        return 3
    if s >= 1 and te >= 1:
        return 3
    if te >= 2:
        return 3
    return -1

def lf_business_consumer_retail(text):
    import re
    t = text.lower()
    consumer = ["customers", "consumer", "shoppers", "stores", "retail", "shopping", "sales", "pricing", "discount", "delivery", "subscription", "service", "product", "brand", "restaurant", "taxi", "ride", "airline", "hotel", "merchant", "checkout", "purchase"]
    anchor = ["company", "business", "firm", "retailer", "brand", "store", "taxi", "uber", "lyft", "restaurant", "chain", "market", "economy", "industry"]
    c = sum(1 for w in consumer if w in t)
    a = sum(1 for w in anchor if w in t)
    if c >= 2 and a >= 1:
        return 2
    if c >= 3:
        return 2
    return -1

def lf_business_workplace_advice(text):
    import re
    t = text.lower()
    advice = ["career", "job", "resume", "interview", "hiring", "promotion", "salary", "workplace", "conference", "networking", "productivity", "leadership", "entrepreneur", "startup", "mentor", "coworker", "boss", "professional", "manager", "employee", "success", "skills", "goals"]
    core = ["business", "company", "companies", "corporate", "marketing", "customers", "sales", "economy", "finance", "bank", "industry", "firm", "brand", "retail", "startup", "entrepreneur", "management"]
    a = sum(1 for w in advice if w in t)
    c = sum(1 for w in core if w in t)
    if a >= 2 and c >= 1:
        return 2
    if c >= 3 and a >= 1:
        return 2
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_business_enterprise, lf_scitech_digital_tech, lf_world_civil_unrest, lf_world_geopolitics, lf_scitech_science_body, lf_world_intl_actor, lf_business_labor_work, lf_world_incident_casualty, lf_scitech_origin_nature, lf_business_money_career, lf_sports_athlete_highlight, lf_world_country_governance, lf_scitech_science_discovery, lf_business_consumer_retail, lf_business_workplace_advice]
