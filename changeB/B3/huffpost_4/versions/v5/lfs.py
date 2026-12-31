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




def lf_business_enterprise_lex(text):
    import re
    t = text.lower()
    terms = [
        r'\bbusiness\b', r'\bcompany\b', r'\bcompanies\b', r'\bmarketing\b',
        r'\bjobs?\b', r'\bfinancial\b', r'\beconomy\b', r'\beconomic\b',
        r'\bcorporate\b', r'\bworkers?\b', r'\bcustomers?\b', r'\bwall st\b',
        r'\btax(es)?\b', r'\bemployees?\b', r'\bstartup\b', r'\brevenue\b',
        r'\bhiring\b', r'\blayoffs?\b', r'\bsales\b', r'\binvestors?\b',
        r'\bprofit\b', r'\bmanagement\b', r'\bemployer\b', r'\bindustry\b'
    ]
    hits = sum(1 for p in terms if re.search(p, t))
    if hits >= 2:
        if re.search(r'\b(game|team|player|coach|championship|ncaa|touchdown|dunk|korea|nuclear|protesters|authorities)\b', t):
            if not re.search(r'\b(business|company|corporate|financial|revenue|profit)\b', t):
                return -1
        return 2
    return -1

def lf_tech_science_cluster(text):
    import re
    t = text.lower()
    tech = [
        r'\bfacebook\b', r'\bapple\b', r'\bgoogle\b', r'\bmicrosoft\b',
        r'\bamazon\b', r'\btwitter\b', r'\bnetflix\b', r'\bsmartphone\b',
        r'\bsoftware\b', r'\bcomputer\b', r'\binternet\b', r'\bcyber\b',
        r'\brobot\b', r'\bai\b', r'\bdigital\b', r'\bdevice\b', r'\bapp\b'
    ]
    sci = [
        r'\bscience\b', r'\bspace\b', r'\bstudy\b', r'\bhumans?\b',
        r'\bbrain\b', r'\bancient\b', r'\bearth\b', r'\bsuggests?\b',
        r'\bresearch\b', r'\bscientists?\b', r'\bdiscovery\b',
        r'\bexperiment\b', r'\buniverse\b', r'\bplanet\b', r'\bspecies\b',
        r'\bdna\b', r'\bgenetic\b', r'\bfossil\b', r'\bneanderthal\b'
    ]
    th = sum(1 for p in tech if re.search(p, t))
    sh = sum(1 for p in sci if re.search(p, t))
    if (th >= 1 and sh >= 1) or th >= 2 or sh >= 2:
        if re.search(r'\b(game|team|player|coach|championship|ncaa|touchdown|dunk)\b', t):
            if not re.search(r'\b(tech|science|study|brain|space|software|computer|internet|cyber|robot|ai)\b', t):
                return -1
        return 3
    return -1

def lf_world_geopol_broad(text):
    import re
    t = text.lower()
    terms = [
        r'\bnorth korea\b', r'\bsouth korea\b', r'\bkorea\b', r'\bnuclear\b',
        r'\bmilitary\b', r'\bunited nations\b', r'\bsecurity council\b',
        r'\bprime minister\b', r'\bpresident\b', r'\bgovernment\b',
        r'\bminister\b', r'\bdiplomat\w*\b', r'\bsummit\b', r'\btreaty\b',
        r'\bsanctions?\b', r'\bmissile\b', r'\bleader\b'
    ]
    hits = sum(1 for p in terms if re.search(p, t))
    if hits >= 2:
        if re.search(r'\b(game|team|player|coach|championship|touchdown|dunk)\b', t):
            if not re.search(r'\b(korea|nuclear|military|united nations|minister)\b', t):
                return -1
        if re.search(r'\b(stock|shares|earnings|revenue|company|corporate|profit)\b', t):
            if not re.search(r'\b(korea|nuclear|military|united nations|minister)\b', t):
                return -1
        return 0
    return -1



def lf_business_work_lex(text):
    import re
    if not text:
        return -1
    t = text.lower()
    pat = r"\b(business\w*|compan(?:y|ies)|corporate|corporation\w*|customer\w*|banks?|banking|tax\w*|jobs?|workers?|employees?|employers?|econom\w*|financ\w*|invest\w*|shareholders?|revenue\w*|profits?|sales|retail\w*|startups?|entrepreneur\w*|founders?|brands?|marketing|advertis\w*|consumer\w*|salar\w*|wages|hiring|hired|layoffs?|merger\w*|acquisition\w*|industry|industries|stocks?|quarterly|earnings|unemployment|inflation|mortgage\w*|debt|credit|insurance|pension\w*|workplace|boss|managers?|clients?|leadership|productivity|manufactur\w*|factory|factories)\b"
    found = set(re.findall(pat, t))
    if len(found) >= 2:
        return 2
    return -1

def lf_tech_digital_lex(text):
    import re
    if not text:
        return -1
    t = text.lower()
    strong = r"\b(facebook|twitter|google|apple|microsoft|internet|online|website\w*|software|hardware|algorithm\w*|cyber\w*|hackers?|hacking|digital|social media|smartphones?|technology|technologies|robots?|artificial intelligence|virtual reality|nasa|planets?|dna|fossils?|species|virtual|devices?|apps?|gadgets?|browsers?|servers?|encryption|privacy)\b"
    soft = r"\b(science|scientific|stud(?:y|ies)|research|brain|space|ancient|cells?|genes?|physics|chemistry|biology|museums?|discover\w*|experiments?|scientists?|evolution|climate|solar|quantum|telescope|asteroids?|mars|moon)\b"
    s = set(re.findall(strong, t))
    f = set(re.findall(soft, t))
    if len(s) >= 1 and (len(s) + len(f)) >= 2:
        return 3
    if len(f) >= 3:
        return 3
    return -1

def lf_world_unrest_lex(text):
    import re
    if not text:
        return -1
    t = text.lower()
    pat = r"\b(protest\w*|clash\w*|riots?|rioters?|tear gas|crackdown|demonstrat\w*|unrest|curfew|marchers?|human rights|rights group|refugee\w*|migrant\w*|asylum|killed|murder\w*|gunmen|militants?|insurgents?|airstrikes?|bombing\w*|terroris\w*|extremists?|massacre|death toll|ceasefire|troops|soldiers?|annexed|embassy|hostages?)\b"
    found = set(re.findall(pat, t))
    if len(found) >= 2:
        return 0
    return -1



def lf_world_nation_politics(text):
    import re
    t = text.lower()
    gov = re.findall(r'\b(president|prime\s+minister|chancellor|foreign\s+minister|government|parliament|election|diplomat\w*|summit|sanctions|treaty|border|refugees?|military|troops|coalition|leader|presidency|regime|opposition)\b', t)
    nation = re.findall(r'\b(congo|myanmar|rohingya|india|russia|china|france|germany|britain|iran|iraq|syria|israel|palestin\w*|afghanistan|pakistan|ukraine|venezuela|korea|japan|turkey|nigeria|kenya|somalia|yemen|libya|egypt|philippines|london|paris|moscow|beijing|cuba|greece|spain|italy|brazil|mexico)\b', t)
    if len(gov) >= 1 and len(nation) >= 1 and len(gov) + len(nation) >= 2:
        return 0
    if len(nation) >= 2:
        return 0
    return -1

def lf_world_crisis_cues(text):
    import re
    t = text.lower()
    if re.search(r'\b(cyberattack|cybersecurity|data\s+breach|algorithm|smartphone|software|app\s+store)\b', t):
        return -1
    cues = re.findall(r'\b(killed|dead|deaths?|attack\w*|bombing|blast|violence|protest\w*|rights|refugees?|displaced|famine|outbreak|epidemic|storm|ferry|quake|earthquake|clashes|militants?|coup|ceasefire|humanitarian|airstrikes?|extremists?|insurgent\w*|migrants?|asylum|condemn\w*|evacuat\w*)\b', t)
    off = re.search(r'\b(officials?|authorities|ministry|government|police|united\s+nations|human\s+rights|aid\s+groups?|rescue|who\s+said|statement)\b', t)
    if len(cues) >= 2:
        return 0
    if len(cues) == 1 and off:
        return 0
    return -1

def lf_tech_science_cues(text):
    import re
    t = text.lower()
    strong = re.findall(r'\b(scientists?|science|studies|study|research\w*|discover\w*|species|evolution|genetic\w*|dna|brain|neuroscience|vaccine|virus|bacteria|fossil\w*|archaeolog\w*|astronom\w*|nasa|telescope|planet|galaxy|spacecraft|physics|chemistry|quantum|molecules?|experiments?|dinosaurs?|ice\s+age|ancient|exoplanet\w*|black\s+hole)\b', t)
    soft = re.findall(r'\b(new|found|finds|shows|reveals|how|why|could|may|museum|animals?|plants?|oceans?|climate|universe|moon|mars|asteroid\w*|cells?|genes?|medical|medication|drug)\b', t)
    if len(strong) >= 2:
        return 3
    if len(strong) == 1 and len(soft) >= 1:
        return 3
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_business_enterprise_lex, lf_tech_science_cluster, lf_world_geopol_broad, lf_business_work_lex, lf_tech_digital_lex, lf_world_unrest_lex, lf_world_nation_politics, lf_world_crisis_cues, lf_tech_science_cues]
