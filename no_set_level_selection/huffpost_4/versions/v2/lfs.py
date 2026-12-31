"""HuffPost 四分类初始规则。国际、体育、商业、科技分别为 0、1、2、3。"""

ABSTAIN = -1


def lf_world_diplomacy(text):
    import re
    t = text.lower()
    diplo = re.search(r'\b(?:prime minister|foreign minister|parliament|presidential election|united nations|ambassadors?|diplomats?|peace talks)\b', t)
    if not diplo:
        return ABSTAIN
    strict_world = re.search(r'\b(?:united nations|peace talks|foreign minister|diplomat|sanctions|treaty|alliance|war|conflict|foreign policy|security council)\b', t)
    econ = re.search(r'\b(?:tax cuts?|tax|bailout|budget|euro|eurozone|economy|economic|finance|financial|market|debt|bank|hiring|net worth|investment|trade|currency|recession|inflation|unemployment|summit(?:s)?)\b', t)
    sports = re.search(r'\b(?:olympics?|world cup|super bowl|nfl|nba|mlb|nhl|football|soccer|baseball|basketball|quarterback|athlete|athletes|team|teams|sports?)\b', t)
    if econ and not strict_world:
        return ABSTAIN
    if sports and not strict_world:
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
    import re
    t = text.lower()
    sport = re.search(r'\b(?:football|soccer|baseball|basketball|tennis|hockey|quarterbacks?|goalkeepers?|touchdowns?|home runs?)\b', t)
    if not sport:
        return ABSTAIN
    strong_play = re.search(r'\b(?:team|teams|player|players|coach|score|scored|season|league|tournament|championship|goal|touchdown|home run|quarterback|goalkeeper|match|playoff)\b', t)
    competition = re.search(r'\b(?:game|games|match|score|scored|coach|season|league|tournament|championship|playoff|playoffs)\b', t)
    business = re.search(r'\b(?:business|company|companies|entrepreneur|investment|investor|market|markets|economic|economy|finance|financial|tax|trade|summit(?:s)?|conference|ceo|server|servers|data|energy|grid)\b', t)
    political = re.search(r'\b(?:president|government|protest(?:s|ers?)?|parliament|congress|senate|election|regime|minister|policy|politics)\b', t)
    tech_sci = re.search(r'\b(?:space|nasa|astronaut|zero gravity|planet|mars|technology|tech|device|app|software|internet|scientist|science|research|study|injury|injuries|concussion|health)\b', t)
    if business and not strong_play:
        return ABSTAIN
    if political and not strong_play:
        return ABSTAIN
    if tech_sci and not competition:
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




def lf_world_geo_lexicon(text):
    import re
    t = text.lower()
    terms = ["north korea", "south korea", "pyongyang", "seoul", "nuclear", "missile", "military", "troops", "ceasefire", "sanctions", "refugee", "rohingya", "protesters", "human rights", "authorities", "officials", "killed", "attack", "bombing", "terror", "militant", "insurgent", "border", "united nations", "diplomat", "foreign minister", "prime minister", "kremlin", "israel", "palestine", "gaza", "syria", "iran", "iraq", "afghanistan", "pakistan", "ukraine", "russia", "china"]
    hits = 0
    for w in terms:
        if w in t:
            hits += 1
    if hits >= 2:
        return 0
    if hits == 1 and re.search(r'\\b(killed|attack|nuclear|missile|protesters|refugee|rohingya|military)\\b', t):
        return 0
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_world_geo_lexicon]
