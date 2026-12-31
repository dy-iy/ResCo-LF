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

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_business_enterprise_lex, lf_world_crossborder_lex, lf_tech_science_lex, lf_world_rights_crisis]
