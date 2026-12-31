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

    t = text.lower()
    if not re.search(r"\b(?:football|soccer|baseball|basketball|tennis|hockey|"
                 r"quarterbacks?|goalkeepers?|touchdowns?|home runs?)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:econom\w*|business|market\w*|investment|revenue|servers?|"
                 r"data|grid|advertis\w*|holiday\w*|christmas|energy)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:space|nasa|astronauts?|satellites?|planets?|robots?)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:elections?|president\w*|prime minister|government|"
                 r"parliament|diplomat\w*|sanctions)\b", t):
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




def lf_business_work_lex(text):
    import re
    t = text.lower()
    t = t.replace("steve jobs", "steve")
    high = [r"\bwall st(reet)?\b", r"\bmarketing\b", r"\bcorporate\b", r"\bemployees?\b", r"\blayoffs?\b", r"\bshareholders?\b", r"\bsmall business\b", r"\bwomen in business\b", r"\bentrepreneur", r"\bstart-?up", r"\brevenue", r"\bprofits?\b", r"\bfinancial\b", r"\beconomy\b", r"\bjobs?\b", r"\bworkers?\b", r"\bcustomers?\b", r"\binvestors?\b", r"\bmerger", r"\bacquisition", r"\bipo\b", r"\bretail\b", r"\bmanufacturing\b", r"\bwages?\b", r"\bsalar(y|ies)\b", r"\btax(es|ation)?\b"]
    mid = [r"\bbusiness\b", r"\bcompan(y|ies)\b", r"\bfirm", r"\bindustry\b", r"\bsales\b", r"\bhiring\b", r"\bmanagement\b", r"\bmarket\b", r"\bbrand", r"\bclient", r"\bcontract", r"\bbudget\b", r"\bdebt\b", r"\bloan", r"\bbank", r"\btrade\b", r"\bexport", r"\bimport", r"\bbillion\b", r"\bmillion\b", r"\bstocks?\b", r"\bshares\b"]
    neg = [r"\bgame\b", r"\bteam\b", r"\bplayer", r"\bcoach\b", r"\btouchdown", r"\bnba\b", r"\bnfl\b", r"\bplayoff", r"\bmovie\b", r"\balbum\b", r"\bcelebrity\b", r"\bnasa\b", r"\bdisease\b", r"\bvirus\b"]
    h = 0
    for p in high:
        if re.search(p, t):
            h += 1
    m = 0
    for p in mid:
        if re.search(p, t):
            m += 1
    n = 0
    for p in neg:
        if re.search(p, t):
            n += 1
    score = h * 2 + m - n * 2
    if h >= 1 and score >= 2:
        return 2
    if score >= 4:
        return 2
    return -1

def lf_world_crisis_rights_lex(text):
    import re
    t = text.lower()
    strong = [r"\bmyanmar\b", r"\brohingya\b", r"\brefugees?\b", r"\bhuman rights\b", r"\bunited nations\b", r"\bnato\b", r"\bsecurity council\b", r"\bprotesters?\b", r"\bauthorities\b", r"\bofficials?\b", r"\bprime minister\b", r"\bparliament\b", r"\bdiplomat", r"\bambassador", r"\bmilitants?\b", r"\binsurgents?\b", r"\bceasefire\b", r"\bmartial law\b", r"\bdeath toll\b", r"\bmassacre\b", r"\bgenocide\b", r"\basylum\b"]
    mid = [r"\bprotest", r"\bkilled\b", r"\bborder", r"\bgovernment\b", r"\bpresident\b", r"\belection", r"\bcrisis\b", r"\battacks?\b", r"\bbombing\b", r"\brights\b", r"\bleader\b", r"\bminister\b", r"\btroops\b", r"\bmilitary\b", r"\bweapons?\b", r"\bwar\b", r"\bpolice\b", r"\barrested\b", r"\bcourt\b", r"\blaw\b", r"\bpakistan", r"\bafghanistan", r"\bsyria", r"\biraq\b", r"\biran\b", r"\bvenezuela", r"\bisrael\b", r"\bgaza\b", r"\byemen\b", r"\bnigeria\b"]
    neg = [r"\bgame\b", r"\bteam\b", r"\bplayer", r"\bcoach\b", r"\bseason\b", r"\btouchdown", r"\bnba\b", r"\bnfl\b", r"\bstock\b", r"\bcompany\b", r"\bearnings\b", r"\bstartup\b", r"\bproduct\b", r"\bgadget"]
    s = 0
    for p in strong:
        if re.search(p, t):
            s += 2
    for p in mid:
        if re.search(p, t):
            s += 1
    for p in neg:
        if re.search(p, t):
            s -= 2
    tail = t[int(len(t) * 0.4):]
    for p in strong:
        if re.search(p, tail):
            s += 1
    return 0 if s >= 3 else -1

def lf_tech_science_mixed_lex(text):
    import re
    t = text.lower()
    sci = [r"\bspace\b", r"\bnasa\b", r"\bgalaxy\b", r"\bplanet", r"\buniverse\b", r"\btelescope", r"\bsatellite", r"\bastronom", r"\barchaeolog", r"\bfossil", r"\bancient\b", r"\bspecies\b", r"\bevolution", r"\bdna\b", r"\bgenes?\b", r"\bbrain\b", r"\bneuroscience\b", r"\bquantum\b", r"\bphysics\b", r"\bchemistry\b", r"\bbiology\b", r"\bvaccine", r"\bvirus", r"\bdisease", r"\bstud(y|ies)\b", r"\bsuggests\b", r"\bscientists?\b", r"\bmuseum", r"\bclimate\b", r"\bearth\b"]
    tech = [r"\bapple\b", r"\bgoogle\b", r"\bfacebook\b", r"\btwitter\b", r"\bmicrosoft\b", r"\bsmartphone", r"\bcomputer", r"\blaptop", r"\bgadget", r"\bdevice", r"\brobot", r"\bartificial intelligence\b", r"\bcyber", r"\balgorithm", r"\bsoftware\b", r"\binternet\b", r"\bdigital\b", r"\bvirtual reality\b", r"\bdata breach\b", r"\bhacker", r"\btech\b", r"\btechnology\b", r"\bsilicon valley\b"]
    neg = [r"\bgame\b", r"\bteam\b", r"\bplayer", r"\bcoach\b", r"\bnba\b", r"\bnfl\b", r"\btouchdown", r"\belection", r"\bpresident\b", r"\bprotest", r"\bkilled\b", r"\bstock\b", r"\bearnings\b", r"\bmovie\b", r"\bcelebrity\b"]
    s = 0
    for p in sci:
        if re.search(p, t):
            s += 1
    for p in tech:
        if re.search(p, t):
            s += 1
    for p in neg:
        if re.search(p, t):
            s -= 1
    if s <= 0:
        return -1
    if re.search(r"\b(nasa|galaxy|dna|quantum|archaeolog\w*|fossil\w*|telescope\w*|neuroscience|artificial intelligence|cyber\w*|robot\w*|satellite\w*)\b", t):
        return 3
    if s >= 2:
        return 3
    return -1

def lf_world_korea_peninsula_geo(text):
    import re
    t = text.lower()
    pats = [r"north korea", r"kim jong", r"korean peninsula", r"missile", r"warhead", r"nuclear (test|weapon|program|deal|talks|threat|armed)", r"ceasefire", r"airstrike", r"air strike", r"pentagon", r"security council", r"militants", r"\btroops\b", r"\bcoup\b"]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_business_work_lex, lf_world_crisis_rights_lex, lf_tech_science_mixed_lex, lf_world_korea_peninsula_geo]
