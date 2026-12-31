"""AGnews 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_world_politics(text):
    import re
    text = text.lower()
    if re.search('\\b(?:president|prime minister|parliament|elections?|diplomats?|united nations)\\b', text):
        return 0
    return ABSTAIN


def lf_world_conflict(text):
    import re
    text = text.lower()
    if re.search('\\b(?:troops|insurgents|ceasefire|peace talks|suicide bomb|militants|hostages)\\b', text):
        return 0
    return ABSTAIN


def lf_sports_competition(text):
    import re
    text = text.lower()
    if re.search('\\b(?:olympic|olympics|grand slam|world cup|championship|tournament|playoffs)\\b', text):
        return 1
    return ABSTAIN


def lf_sports_results(text):
    import re
    text = text.lower()
    if re.search('\\b(?:soccer|baseball|basketball|tennis|touchdown|quarterback|striker|home run)\\b', text):
        return 1
    return ABSTAIN


def lf_business_earnings(text):
    import re
    text = text.lower()
    if re.search('\\b(?:quarterly (?:profit|earnings|revenue)|net (?:profit|income)|stock market|share price|wall street)\\b', text):
        return 2
    return ABSTAIN


def lf_business_economy(text):
    import re
    text = text.lower()
    if re.search('\\b(?:interest rates?|federal reserve|inflation|trade deficit|crude oil|unemployment|merger|acquisition)\\b', text):
        return 2
    return ABSTAIN


def lf_technology_computing(text):
    import re
    text = text.lower()
    if re.search('\\b(?:software|computer|computers|internet|cybersecurity|operating system|search engine|microchip|semiconductor)\\b', text):
        return 3
    return ABSTAIN


def lf_technology_science(text):
    import re
    text = text.lower()
    if re.search('\\b(?:nasa|spacecraft|satellite|astronomers|scientists|genome|mars rover|stem cells)\\b', text):
        return 3
    return ABSTAIN




def lf_business_fx_commodities(text):
    t = text.lower()
    strong = ['dollar', 'euro', 'yen', 'oil prices', 'crude oil', 'crude', 'stocks', 'bonds', 'currency', 'exchange rate', 'treasury']
    weak = ['percent', 'rose', 'fell', 'gain', 'loss', 'market', 'trading', 'investor']
    s = 0
    for w in strong:
        if w in t:
            s += 1
    wc = 0
    for w in weak:
        if w in t:
            wc += 1
    if s >= 2 or (s >= 1 and wc >= 2):
        return 2
    return -1



def lf_sports_team_league_context(text):
    t = text.lower()
    strong = ["coach", "team", "league", "season", "player", "roster", "quarterback", "pitcher", "forward", "guard", "catcher", "midfielder", "striker", "defender"]
    event = ["game", "match", "win", "won", "victory", "points", "scored", "cup", "tournament", "series", "playoff", "final", "semifinal", "overtime", "inning", "wicket"]
    s = 0
    for w in strong:
        if w in t:
            s += 1
    e = 0
    for w in event:
        if w in t:
            e += 1
    if s >= 1 and e >= 1:
        return 1
    return -1



def lf_biz_corporate_deal_cues(text):
    import re
    t = text.lower()
    cues = 0
    for w in ["merger", "acquisition", "buyout", "tender offer", "takeover", "cash and stock", "divest", "spinoff", "joint venture", "private equity", "initial public offering", "stake in"]:
        if w in t:
            cues += 1
    if "investor.reuters.com" in t or "ticker=" in t:
        cues += 1
    if re.search(r"\b(inc|corp|ltd|co)\b", t) and re.search(r"(\$|million|billion)", t):
        cues += 1
    if cues >= 1 and re.search(r"\b(shares?|stocks?|deal|bid|percent|million|billion|analyst)\b", t):
        return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_sports_team_league_context, lf_biz_corporate_deal_cues]
