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
    '''运动项目、场上角色和得分方式。'''
    import re

    t = text.lower()
    if not re.search(r"\b(?:football|soccer|baseball|basketball|tennis|hockey|quarterbacks?|goalkeepers?|touchdowns?|home runs?)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:nasa|astronaut|outer space|in space|scientists?|servers?|business|investment|investors?|economy|economic|ceo|corp|presidential election|covid|coronavirus|pandemic)\b", t):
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




def lf_world_state_authority(text):
    import re
    t = text.lower()
    pat = r'\b(?:presidents?|prime ministers?|governments?|authorities|officials?|military|troops|armed forces|parliament|ministry|diplomats?|diplomacy|international|sanctions?|nuclear|missiles?|warships?|summit|treat(?:y|ies)|ceasefire|refugees?|humanitarian|coalition|regimes?|coup|embass(?:y|ies)|united nations|security council|killed|protests?|protesters?|demonstrat\w*|violence|attacks?|bombing|terror\w*|rohingya|myanmar|north korea|south korea|syria|syrian|ukrain\w*|israel\w*|palestin\w*|gaza|iran\w*|iraq\w*|venezuela|afghanistan|pakistan\w*|nigeria|kenya|korea\w*)\b'
    hits = set(re.findall(pat, t))
    bad = set(re.findall(r'\b(?:game|games|teams?|players?|coach|season|playoffs?|championship|league|nba|nfl|touchdown|dunk|lebron|curry|ncaa)\b', t))
    if len(bad) >= 2:
        return -1
    if len(bad) == 1 and len(hits) < 3:
        return -1
    if len(hits) >= 2:
        return 0
    return -1

def lf_business_workplace_lexicon(text):
    import re
    t = text.lower()
    biz = r'\b(?:business(?:es)?|compan(?:y|ies)|corporat\w*|firms?|startups?|start-ups?|entrepren\w*|founders?|executives?|managers?|employees?|workers?|workforce|staff|jobs?|hiring|layoffs?|unemployment|wages?|salaries|salary|income|revenue|profits?|sales|shares|stocks?|investors?|investing|investment|shareholders?|markets?|economy|economic|financial|finance|banks?|banking|lending|loans?|credit|debt|tax(?:es|ation)?|budget|trade|tariffs?|exports?|imports?|retail|consumer|consumers|customers?|marketing|advertis\w*|ecommerce|e-commerce|wall st|wall street|nasdaq|dow jones|merger|acquisition|ipo|quarterly|payroll|pension|insurance|mortgage|retailer)\b'
    counter = r'\b(?:game|games|teams?|players?|coach|season|playoffs?|championship|league|touchdown|dunk|lebron|curry|ncaa|sports?|apple|facebook|google|microsoft|smartphones?|software|robots?|nasa|planets?|study|scientists?|brain|cancer|celebrity|movie|film|music|album|fashion|recipe|diet|weight)\b'
    b_hits = set(re.findall(biz, t))
    c_hits = set(re.findall(counter, t))
    if len(b_hits) >= 3 and len(b_hits) - 2 * len(c_hits) >= 2:
        return 2
    if len(b_hits) >= 2 and len(c_hits) == 0 and re.search(r'\b(?:business|company|companies|financial|economy|corporate|employees?|workers?|jobs?|customers?|wall st|tax|revenue|stocks?|shares|banks?|marketing)\b', t):
        return 2
    return -1

def lf_scitech_digital_science(text):
    import re
    t = text.lower()
    plat = set(re.findall(r'\b(?:apple|android|facebook|google|microsoft|amazon|twitter|youtube|instagram|netflix|tesla|uber|snapchat|tiktok|samsung|sony|intel)\b', t))
    tech = set(re.findall(r'\b(?:smartphones?|tablets?|laptops?|computers?|software|hardware|app|apps|algorithms?|internet|online|websites?|social media|cyber\w*|privacy|hack(?:er|ers|ing|ed)?|malware|encryption|artificial intelligence|ai|robots?|robotics|gadgets?|devices?|virtual reality|cloud|platforms?|streaming|browsers?|chips?|semiconductors?|technolog\w*)\b', t))
    sci = set(re.findall(r'\b(?:science|scientists?|study|studies|fossils?|ancient|species|evolution|dna|genome|neuroscience|brain|nasa|telescope|asteroid|planets?|mars|moon|universe|cosmos|archaeolog\w*|museum)\b', t))
    strong = re.search(r'\b(?:the science of|science behind|new study|study finds?|according to a (?:new )?study|scientists? (?:say|find|found|discover\w*)|\d[\d,]*\s+years? ago|nasa|telescope|fossils?|species|evolution|genome|neuroscience|asteroid)\b', t)
    biz = set(re.findall(r'\b(?:stocks?|shares|revenue|profits?|earnings|investors?|quarterly|sales|acquisition|merger|ipo|wall street|compan(?:y|ies)|business(?:es)?|customers|markets?|prices?)\b', t))
    sports = set(re.findall(r'\b(?:game|games|teams?|players?|coach|season|playoffs?|championship|league|nba|nfl|touchdown|dunk|lebron|curry|ncaa)\b', t))
    if plat:
        if sports:
            return -1
        if len(biz) == 0:
            return 3
        if len(biz) == 1 and (tech or sci):
            return 3
        return -1
    if len(tech) >= 2 and len(biz) < 1 and not sports:
        return 3
    if strong and not biz and not sports:
        return 3
    if len(sci) >= 2 and not biz and not sports:
        return 3
    return -1

def lf_world_crisis_lexicon(text):
    import re
    t = text.lower()
    world = r'\b(?:government|minister|president|presidential|officials?|authorities|military|troops|conflict|wars?|violence|attacks?|bombing|terror\w*|crisis|emergency|refugees?|displaced|humanitarian|sanctions?|diplomat\w*|treat(?:y|ies)|borders?|elections?|parliament|coalition|regimes?|protest(?:s|ers?)?|demonstrat\w*|killed|murder\w*|deaths?|injured|arrested|detained|police|prison|trial|court|international|foreign|abroad|nation\w*|united nations|human rights|outbreak|epidemic|virus|measles|north korea|south korea|korea|japan|china|india|pakistan|afghanistan|iran|iraq|syria|israel\w*|palestin\w*|gaza|russia|ukrain\w*|europe\w*|britain|british|france|germany|nigeria|kenya|africa|myanmar|rohingya|venezuela)\b'
    other = r'\b(?:game|games|teams?|players?|coach|season|playoffs?|championship|league|nba|nfl|touchdown|dunk|lebron|curry|sports?|business|compan(?:y|ies)|stocks?|market|revenue|profit|investors?|startup|technolog\w*|software|devices?|apple|google|facebook|app|apps|smartphones?|computers?|celebrity|movie|film|music|album|fashion|recipe|cancer|diet|weight|wedding)\b'
    w_hits = set(re.findall(world, t))
    o_hits = set(re.findall(other, t))
    if len(w_hits) >= 3 and len(w_hits) - 2 * len(o_hits) >= 2:
        return 0
    if len(w_hits) >= 2 and len(o_hits) == 0 and re.search(r'\b(?:korea|syria|pakistan|myanmar|rohingya|ukrain\w*|israel\w*|iran|iraq|afghanistan|nigeria|kenya|united nations|human rights|authorities|officials|military|troops|terror\w*)\b', t):
        return 0
    return -1

def lf_business_founder_org(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:women in business|small business|in business:)\b', t):
        return 2
    biz = set(re.findall(r'\b(?:business(?:es)?|compan(?:y|ies)|corporat\w*|firms?|startups?|start-ups?|entrepren\w*|founders?|co-founders?|founded|launched|sole[- ]owner|managing director|managing partner|consulting|marketing|sales|customers|clients|employees?|revenue|ventures?)\b', t))
    tech = set(re.findall(r'\b(?:apple|android|google|facebook|microsoft|software|smartphones?|devices?|internet|online|robots?|ai|app|apps)\b', t))
    if len(biz) >= 2 and len(biz) > len(tech) and re.search(r'\b(?:founder|founded|launched|startup|start-up|company|business|entrepren\w*|owner)\b', t):
        return 2
    return -1



def lf_sports_athlete_competition(text):
    import re
    t = text.lower()
    specific = "nba|nfl|nhl|mlb|ncaa|olympic|olympics|gold medal|medal|medals|dunk|dunks|touchdown|inning|innings|soccer|basketball|baseball|football|hockey|tennis|golfer|golf|rookie|all-star|all star|coach|coaches|championship|tournament|playoff|playoffs|snowboard|snowboarding|quarterback|goalkeeper|referee|skier|halftime|buzzer|slalom|marathon|welterweight|heavyweight|grand slam|sprint|dribble|rebound"
    generic = "game|games|win|wins|won|team|teams|player|players|season|score|scored|points|fans|athlete|athletes|roster|match|matches|victory|defeated|beat"
    s = set(re.findall(r"\b(" + specific + r")\b", t))
    g = set(re.findall(r"\b(" + generic + r")\b", t))
    if len(s) >= 2:
        return 1
    if len(s) == 1 and len(g) >= 1:
        return 1
    if len(s) == 0 and re.search(r"\b(game|games)\b", t) and re.search(r"\b(win|wins|won|defeated|beat|victory|scored)\b", t) and len(g) >= 3:
        return 1
    return -1

def lf_business_career_advice(text):
    import re
    t = text.lower()
    core = "manager|managers|boss|bosses|workplace|employee|employees|employer|career|careers|salary|salaries|resume|productivity|deadline|deadlines|promotion|coworker|coworkers|leadership|hiring|entrepreneur|entrepreneurs|startup|startups|freelance|freelancer|negotiate|negotiation|networking|mentor|mentors|burnout|recruiter|supervisor|colleague|colleagues|job search|side hustle|work-life balance|interview"
    hits = set(re.findall(r"\b(" + core + r")\b", t))
    advice = re.search(r"\b(how to|tips|advice|ways to|steps to|strategies|guide|should you|you should)\b", t)
    if len(hits) >= 2:
        return 2
    if len(hits) == 1 and advice and re.search(r"\b(" + core + r")\b", t[:100]):
        return 2
    return -1

def lf_world_foreign_politics(text):
    import re
    t = text.lower()
    if re.search(r"\b(nba|nfl|nhl|mlb|ncaa|touchdown|quarterback|playoff|playoffs|goalkeeper|roster|dunk|home run|world series|super bowl)\b", t):
        return -1
    foreign = r"\b(french|france|britain|british|england|scotland|ireland|german|germany|russia|russian|moscow|china|chinese|beijing|india|indian|delhi|korea|korean|seoul|japan|japanese|tokyo|brazil|brazilian|latin america|mexico|mexican|israel|israeli|palestinian|palestinians|iran|iranian|iraq|syria|syrian|turkey|turkish|ukraine|afghanistan|pakistan|nigeria|kenya|egypt|venezuela|colombia|spain|spanish|italy|italian|greece|poland|hungary|philippines|indonesia|thailand|vietnam|myanmar|cuba|canada|canadian|australia|europe|european|united nations|nato|oxfam|asylum seekers)\b"
    if not re.search(foreign, t):
        return -1
    strong = r"\b(president|prime minister|minister|parliament|election|elections|referendum|sanctions|troops|military|militant|militants|rebel|rebels|embassy|ambassador|diplomat|diplomacy|treaty|summit|coalition|lawmakers|government|regime|killed|wounded|shooting|bombing|attack|earthquake|hurricane|flooding|refugee|refugees|coup|protest|protesters|vote|votes)\b"
    hits = set(re.findall(strong, t))
    global_ctx = re.search(r"\b(world|global|international|abroad|foreign|overseas|countries|nations)\b", t)
    if len(hits) >= 2:
        return 0
    if len(hits) == 1 and global_ctx:
        return 0
    return -1

def lf_business_money_economy(text):
    import re
    t = text.lower()
    strong = "business|businesses|company|companies|corporate|corporation|industry|industries|marketing|economy|economic|economists|tax|taxes|retail|retailers|stores|workers|wages|salary|salaries|inflation|revenue|profit|profits|bankruptcy|layoffs|startup|startups|entrepreneur|entrepreneurs|investors|stocks|wall street|consumers|consumer|commerce|tariff|tariffs|mortgage|debt|retirement|wealth|income|budget|financial|finance|merger|acquisition|franchise|brand|brands"
    hits = set(re.findall(r"\b(" + strong + r")\b", t))
    if len(hits) >= 3:
        return 2
    if len(hits) == 2 and re.search(r"\b(money|market|markets|prices|cost|costs|sales|paid|job|jobs|work|growth|hire|hiring|invest|investment|shares|trade)\b", t):
        return 2
    return -1

def lf_scitech_science_terms(text):
    import re
    t = text.lower()
    strong = "species|fossil|fossils|dna|genome|genes|quantum|molecule|molecules|chemistry|chemists|physics|physicists|astronomers|astronomy|planet|planets|galaxy|telescope|nasa|asteroid|orbit|spacecraft|microbes|bacteria|neuroscience|antibiotic|antibiotics|laboratory|biologists|ecosystem|evolution|extraterrestrial|scientific|science|animals|insects|spiders|dinosaurs|caterpillar|neanderthal"
    weak = "study|studies|research|scientists|scientist|discovery|discovered|experiment|experiments|brain|brains|earth|humans|space|tech|technology|app|apps|google|microscope|cells|video|photos"
    s = set(re.findall(r"\b(" + strong + r")\b", t))
    w = set(re.findall(r"\b(" + weak + r")\b", t))
    if len(s) >= 2:
        return 3
    if len(s) == 1 and len(w) >= 2:
        return 3
    if len(s) == 1 and re.search(r"\b(new research|study finds|new study|published in|scientists say)\b", t):
        return 3
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_world_state_authority, lf_business_workplace_lexicon, lf_scitech_digital_science, lf_world_crisis_lexicon, lf_business_founder_org, lf_sports_athlete_competition, lf_business_career_advice, lf_world_foreign_politics, lf_business_money_economy, lf_scitech_science_terms]
