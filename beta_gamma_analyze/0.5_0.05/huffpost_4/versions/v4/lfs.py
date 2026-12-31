"""HuffPost 四分类初始规则。国际、体育、商业、科技分别为 0、1、2、3。"""

ABSTAIN = -1


def lf_world_diplomacy(text):
    """政府首脑、国际组织和外交活动（加财政/商业与体育语境守卫）。"""
    import re

    t = text.lower()
    if not re.search(r"\b(?:prime minister|foreign minister|parliament|presidential election|"
                     r"united nations|ambassadors?|diplomats?|peace talks)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:bailouts?|eurozone|euro-zone|euro zone|tax(?:es)?|budget|"
                 r"deficit|debt|economy|economic|markets?|stocks?|investors?|"
                 r"net worth|hiring|fiscal|monetary|central bank|gdp|inflation|"
                 r"recession|most expensive|fundrais\w*|shareholders?)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:sports?|football|soccer|basketball|nfl|nba|quarterback|"
                 r"athletes?|olympics?)\b", t) and re.search(r"\bambassadors?\b", t):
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




def lf_world_geopolitics_lex(text):
    t = text.lower()
    strong = ['ceasefire','airstrike','air strike','humanitarian crisis','rohingya','coup','state-run news agency','war crimes','massacre','militants','insurgents','nuclear test','ballistic missile','missile launch','foreign ministry','united nations','security council','refugees','taliban']
    for s in strong:
        if s in t:
            return 0
    terms = ['korea','nuclear','missile','military','troops','diplomat','diplomatic','embassy','parliament','sanctions','protesters','protests','civilians','myanmar','syria','iran','iraq','israel','palestinian','gaza','russia','ukraine','venezuela','isis','terrorism','authorities','officials','killed','arrested','murder','police','human rights','border','summit','treaty','coalition','extremists','rebels','afghanistan','pakistan','yemen']
    hits = 0
    for s in terms:
        if s in t:
            hits += 1
    sports = ['nba','nfl','touchdown','playoff','dunk','championship','quarterback','home run','world series','super bowl','game 7','roster','coach']
    biz = ['company','companies','business','stock','stocks','earnings','revenue','profit','investors','shares','marketing','employee','employees']
    if any(x in t for x in sports):
        return -1
    if hits >= 2 and not any(b in t for b in biz):
        return 0
    return -1

def lf_business_economy_lex(text):
    t = text.lower()
    strong = ['wall st','wall street','economy','economic','marketing','financial','corporate','entrepreneur','startup','start-up','revenue','earnings','profit','profits','merger','acquisition','investors','stock market','banking','inflation','tax cut','tariffs','trade war','gdp','ipo','venture capital','supply chain','retail sales','consumer spending','jobs report','unemployment']
    for s in strong:
        if s in t:
            return 2
    if 'business' in t:
        return 2
    terms = ['company','companies','firm','firms','tax','workers','employees','customers','sales','hiring','layoffs','wages','loans','debt','budget','trade','market','stocks','executive','executives','founder','consumer','consumers','banks','price','prices','salary','salaries']
    hits = 0
    for s in terms:
        if s in t:
            hits += 1
    if hits < 3:
        return -1
    if any(x in t for x in ['touchdown','nba','nfl','playoff','dunk','championship','quarterback','home run','world series','super bowl']):
        return -1
    tech = ['apple','google','facebook','microsoft','app','apps','software','device','devices','smartphone','laptop','robot','robots','internet','twitter','cyber','algorithm']
    if any(x in t for x in tech) and not any(x in t for x in ['revenue','earnings','profit','profits','stock','stocks','shares','merger','acquisition','ipo','sales','investors']):
        return -1
    return 2

def lf_scitech_research_lex(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:touchdown|nba|nfl|playoffs?|dunk|championship|quarterback|home run|world series|super bowl|olympics?|medal(?:ist)?|skiing|snowboarding|football|soccer|basketball|hockey|athlete|athletes|coach|tournament)\b", t):
        return ABSTAIN
    if 'evolution' in t and re.search(r"\b(?:species|biology|biological|genetic|genome|fossils?|darwin|natural selection|ape|ancestor|ancestors)\b", t):
        return 3
    strong = ['nasa','scientists','scientific','science','brain','neanderthal','fossils','fossil record','fossilized','genome','dna','telescope','galaxy','universe','asteroid','spacecraft','rocket launch','space exploration','outer space','space station','space program','artificial intelligence','machine learning','algorithm','robot','robots','smartphone','virtual reality','self-driving','cyber attack','cybersecurity','dinosaur','prehistoric']
    for s in strong:
        if s in t:
            return 3
    terms = ['space','planet','earth','humans','ancient','million years','years ago','bones','archaeology','virus','vaccine','cells','technology','tech','internet','online','digital','computer','computers','device','devices','app','apps','facebook','google','apple','microsoft','twitter','amazon','data','engineers','engineer','software','study','research']
    hits = 0
    for s in terms:
        if s in t:
            hits += 1
    if hits < 3:
        return ABSTAIN
    if any(x in t for x in ['touchdown','nba','nfl','playoff','dunk','championship','quarterback','home run','world series','super bowl','olympics','football','soccer','hockey','skiing','snowboarding']):
        return ABSTAIN
    if any(x in t for x in ['merger','acquisition','ipo','earnings','revenue','profit','stocks','shareholders','wall st','layoffs','job cuts','marketing','advertising','sales','ceo','companies']):
        return ABSTAIN
    return 3

def lf_business_workplace_lex(text):
    t = text.lower()
    phrases = ['job cuts','cutting jobs','cut jobs','layoffs','laid off','lay off','unemployment','minimum wage','wage growth','workforce','employees','workers','hiring','human resources','job market','jobs report','full-time','part-time','workplace','recruiter','recruiting','severance','benefits package','labor union','union workers','work from home','gig economy','freelance','job interview','job opening','job openings','staffing']
    hits = 0
    for s in phrases:
        if s in t:
            hits += 1
    if hits < 2:
        if 'employees' in t and ('company' in t or 'companies' in t):
            return 2
        return -1
    block = ['airstrike','militants','troops','refugees','killed','bomb','missile','ceasefire','protesters','touchdown','nba','nfl','playoff','dunk','championship','quarterback','roster','coach']
    if any(x in t for x in block):
        return -1
    return 2



def lf_scitech_internet_media(text):
    import re
    t = text.lower()
    cues = 0
    for w in ('facebook','google','apple','twitter','youtube','instagram','snapchat','internet','online','app','apps','website','web','social media','digital','privacy','hackers','hacking','cyber','cybersecurity','data','algorithm','software','smartphone','device','streaming','platform','technology','tech','startup','startups','robot','robots','drone','virtual reality'):
        if re.search(r'\b' + w + r'\b', t):
            cues += 1
    if cues >= 2 and not re.search(r'\b(coach|touchdown|quarterback|playoffs?|roster|dunk|scoreless)\b', t):
        return 3
    if cues >= 1 and re.search(r'\b(tech|technology|digital|internet|social media|software|app)\b', t) and re.search(r'\b(launch|launched|update|users?|company|companies|feature|features)\b', t):
        return 3
    return -1

def lf_business_jobs_pay(text):
    import re
    t = text.lower()
    job = re.search(r'\b(jobs?|hiring|hire|layoffs?|laid off|unemployment|salary|salaries|wages?|pay|paying|income|workers?|employees?|employers?|workforce|career|careers|resume|interview|promotion|benefits|compensation|minimum wage|freelance|professionals?)\b', t)
    org = re.search(r'\b(companies|company|firms?|employers?|industry|industries|workplace|office|recruit(?:er|ing|ment)?|cuts?|cutting)\b', t)
    if job and org:
        return 2
    if re.search(r'\b(jobs?|hiring|layoffs?|unemployment|salary|salaries|wages?|minimum wage|workers?|employees?)\b', t) and re.search(r'\b(cut|cuts|cutting|worst|best|paying|pay|wage|salary|career|work|report|study)\b', t):
        return 2
    return -1

def lf_world_intl_orgs(text):
    import re
    t = text.lower()
    org = re.search(r'\b(united nations|u\.n\.|unesco|unicef|nato|european union|e\.u\.|world bank|red cross|human rights watch|amnesty international|world health organization)\b', t)
    crisis = re.search(r'\b(refugees?|humanitarian|outbreak|epidemic|measles|ebola|famine|malnutrition|relief|death toll|displaced|migrants?|asylum)\b', t)
    geo = re.search(r'\b(congo|syria|yemen|africa|asia|europe|latin america|middle east|ukraine|myanmar|rohingya|korea|india|turkey|iran|iraq|afghanistan|pakistan|israel|palestine|sri lanka|south africa)\b', t)
    if (org and (crisis or geo)) or (crisis and geo and re.search(r'\b(killed|died|deaths?|officials?|authorities|government|ministry|banned|ban)\b', t)):
        return 0
    return -1

def lf_world_officials_safety(text):
    import re
    t = text.lower()
    official = re.search(r'\b(officials?|authorities|government|ministry|police|president|prime minister|minister|lawmakers?|parliament|court)\b', t)
    action = re.search(r'\b(banned|ban|curfew|arrested|detained|rights|protest(?:ers|s)?|crackdown|death toll|killed|died|deaths?|election|vote|public safety|security)\b', t)
    geo = re.search(r'\b(capital|country|nation|turkey|sri lanka|congo|india|china|russia|france|germany|britain|uk|south africa|nigeria|kenya|egypt|brazil|mexico|japan|australia|indonesia|pakistan|afghanistan|iran|iraq|syria|ukraine|israel|palestine|korea)\b', t)
    if official and action and geo:
        return 0
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_world_geopolitics_lex, lf_business_economy_lex, lf_scitech_research_lex, lf_business_workplace_lex, lf_scitech_internet_media, lf_business_jobs_pay, lf_world_intl_orgs, lf_world_officials_safety]
