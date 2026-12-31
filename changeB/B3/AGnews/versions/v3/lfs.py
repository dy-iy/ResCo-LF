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

def lf_world_mideast_nuclear(text):
    t = text.lower()
    mideast = ['iran', 'tehran', 'iaea', 'uranium', 'enrichment', 'palestinian', 'arafat', 'yasser', 'israel', 'gaza', 'west bank', 'hamas', 'hezbollah', 'lebanon']
    nuclear = ['nuclear', 'atomic', 'warhead', 'reactor', 'weapon']
    m = 0
    n = 0
    for w in mideast:
        if w in t:
            m += 1
    for w in nuclear:
        if w in t:
            n += 1
    if m >= 2 or (m >= 1 and n >= 1):
        return 0
    return -1

def lf_sports_cricket_terms(text):
    t = text.lower()
    import re
    if 'cricket' in t:
        if re.search(r'\b(innings|wicket|batsman|bowler|spinner|test|series|one-day|odi|south africa|india|australia|england|pakistan|sri lanka|west indies|new zealand)\b', t):
            return 1
    if re.search(r'\b(test match|test series|first test|second test|third test)\b', t) and re.search(r'\b(india|south africa|australia|england|pakistan|sri lanka|west indies|new zealand)\b', t):
        return 1
    return -1



def lf_sports_team_league(text):
    t = text.lower()
    strong = ['coach', 'coaches', 'season', 'league', 'victory', 'scored', 'points', 'touchdown', 'quarterback', 'pitcher', 'home run', 'playoffs', 'playoff', 'tournament', 'football', 'baseball', 'hockey', 'soccer', 'tennis', 'golf', 'nfl', 'nba', 'mlb', 'nhl', 'cup', 'roster', 'defeated', 'defeat', 'semifinal', 'quarterfinal', 'inning', 'rebounds', 'assists', 'goalkeeper', 'striker', 'wicket', 'batting', 'bowler']
    general = ['team', 'teams', 'game', 'games', 'win', 'wins', 'night', 'sports', 'player', 'players', 'match', 'final', 'club', 'athlete', 'athletes', 'injury', 'draft', 'franchise']
    s = 0
    g = 0
    for w in strong:
        if w in t:
            s += 1
    for w in general:
        if w in t:
            g += 1
    if s >= 2 or (s >= 1 and g >= 2):
        return 1
    return -1

def lf_business_finance_signals(text):
    t = text.lower()
    strong = ['stocks', 'shares', 'investor', 'investors', 'profit', 'profits', 'revenue', 'revenues', 'earnings', 'bankruptcy', 'retail', 'consumer', 'spending', 'inflation', 'dividend', 'nasdaq', 'dow jones', 'federal reserve', 'shareholders', 'acquisition', 'buyout', 'quarterly', 'fiscal']
    general = ['percent', 'billion', 'million', 'sales', 'prices', 'oil', 'crude', 'market', 'markets', 'trading', 'stock', 'economy', 'economic', 'gdp', 'unemployment', 'payroll', 'deficit', 'budget', 'company', 'companies', 'corp', 'inc', 'ltd']
    s = 0
    g = 0
    for w in strong:
        if w in t:
            s += 1
    for w in general:
        if w in t:
            g += 1
    if s >= 2:
        return 2
    if s >= 1 and (s + g) >= 3:
        return 2
    return -1

def lf_world_disaster_detention(text):
    import re
    t = text.lower()
    disaster = re.search(r'\b(explosion|blast|bomb(?:ing)?|mine|mine[sd]?|rescuers?|rescue|trapped|collapse|crash|ferry|fire|flood|earthquake|storm|typhoon|hurricane|wreck|derail(?:ed|ment)?)\b', t)
    casualty = re.search(r'\b(killed|killing|dead|deaths?|injured|wounded|missing|casualt(?:y|ies)|perished)\b', t)
    officials = re.search(r'\b(police|officials?|authorities|government|military|troops|forces)\b', t)
    if disaster and (casualty or officials):
        return 0
    detention = re.search(r'\b(detained|detention|house arrest|arrested|jailed|imprisoned|opposition|protest(?:s|ers?|ing)?|demonstration|rally)\b', t)
    leader = re.search(r'\b(leader|party|government|officials?|police|minister|president|activist|dissident)\b', t)
    if detention and leader:
        return 0
    if casualty and re.search(r'\b(baghdad|iraq|afghanistan|military|troops|forces|militant|insurgent|bomb|attack)\b', t):
        return 0
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_sports_team_league, lf_business_finance_signals, lf_world_disaster_detention]
