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



def lf_tech_digital_media(text):
    import re
    t = text.lower()
    if re.search(r'\b(peer[- ]?to[- ]?peer|file[- ]?sharing|file[- ]?swapping|kazaa|sharman|napster|downloads?|downloaded|downloading|music piracy|copyright|online shoppers?|web ?site|website|online service|subscribers?|broadband|wireless|mobile phones?|cell phones?|handheld|video games?|gaming|game console|console|nintendo|playstation|xbox|mp3|streaming|digital (music|camera|video|media|recording)|users?|browser|search engine|portal|online|microsoft)\b', t):
        if re.search(r'\b(stock|shares|billion|million|merger|earnings|revenue|profit|bank|fund)\b', t) and not re.search(r'\b(online|web|digital|users?|mobile|phone|video|music|file|game|console|nintendo|microsoft)\b', t):
            return -1
        return 3
    return -1

def lf_tech_science_research(text):
    import re
    t = text.lower()
    if re.search(r'\b(space|spacecraft|space station|orbit|orbiting|satellite|planets?|mars|moon|telescope|astronomers?|galaxy|universe|rocket launch|genome|genetic|dna|molecular|quantum|physics|biolog(y|ist|ists)|species|fossil|archaeolog(y|ist)|climate|environmental study|researchers?|laboratory|discovery|invention|patent|scientific study|technology)\b', t):
        if re.search(r'\b(stock|shares|billion|million|merger|earnings|revenue|profit|bank|fund|company said|corp|inc|ltd)\b', t) and not re.search(r'\b(space|satellite|genome|dna|quantum|physics|biology|species|fossil|archaeolog|climate|telescope|planet|mars|moon)\b', t):
            return -1
        return 3
    return -1

def lf_world_diplomacy_conflict(text):
    import re
    t = text.lower()
    if re.search(r'\b(united nations|u\.?n\.?|security council|foreign ministry|foreign minister|diplomat|diplomats|embassy|consulate|peace talks|ceasefire|sanctions|troops|military|rebels|insurgents|militants|violence|killed|wounded|attack|bombing|explosion|clashes|detained|arrested|released|aid workers|aid chief|humanitarian|refugees?|border|region|government officials?|official said|spokesman|spokeswoman)\b', t):
        if re.search(r'\b(team|game|coach|player|championship|league|match|goal|touchdown|basketball|football|baseball|soccer)\b', t):
            return -1
        if re.search(r'\b(stock|shares|billion|merger|earnings|revenue|profit|bankruptcy|bank|fund)\b', t) and not re.search(r'\b(government|military|troops|killed|war|rebels|violence|minister|united nations|embassy|aid)\b', t):
            return -1
        if re.search(r'\b(web|online|users|mobile|phone|video game|console|nintendo|microsoft|satellite|spacecraft)\b', t) and not re.search(r'\b(government|military|troops|killed|war|rebels|violence|minister|united nations|embassy|aid)\b', t):
            return -1
        return 0
    return -1



def lf_business_corporate_actions(text):
    import re
    t = text.lower()
    entity = r'\b(?:company|companies|corp|corporation|inc|firm|group|bank|airways|retailer|manufacturer|producer|gas\s+company)\b'
    action = r'\b(?:acquisition|acquire|merger|merge|buyout|takeover|stake|bid|shareholder|shareholders|board|chief\s+executive|ceo|chairman|vice\s+chairman|bankruptcy|creditors|restructuring|layoffs?|lay\s+off|job\s+cuts|resigned|retire|retirement|appointed|named|hired|fired|profit\s+warning|quarterly\s+results)\b'
    if re.search(action, t) and re.search(entity, t):
        return 2
    if re.search(r'\b(?:bankruptcy|creditors|merger|acquisition|buyout|takeover)\b', t):
        return 2
    return -1

def lf_sports_roster_gameplay(text):
    import re
    t = text.lower()
    strong = r'\b(?:coach|coaches|quarterback|pitcher|catcher|outfielder|roster|lineup|playoffs?|championship|league|match|scored|goals?|touchdown|innings?|rebounds?|assists?|ejected|suspended|penalty|guard|forward|defender)\b'
    context = r'\b(?:team|teams|game|games|season|player|players|win|wins|won|loss|losses|lead|leads|beat|defeated|play|played|playing|start|started|starting|night|fans|referee|series|points|score|scores|scoring|manager|managers)\b'
    if re.search(strong, t) and re.search(context, t):
        return 1
    contexts = re.findall(r'\b(?:team|teams|game|games|season|player|players|win|wins|won|loss|losses|beat|defeated|played|fans|referee|series|score|scores)\b', t)
    if len(contexts) >= 2:
        return 1
    return -1

def lf_tech_gaming_disc_html(text):
    import re
    t = text.lower()
    if '&lt;strong&gt;' in t or '&lt;/strong&gt;' in t or '&lt;strong' in t:
        return 3
    if re.search(r'\b(?:video\s*games?|console|gaming|playstation|xbox|nintendo|hd\s*dvd|dvd|blu-?ray|optical\s+disc|next-generation\s+dvd|pc\s+game)\b', t):
        return 3
    if ('&lt;p&gt;' in t or '&lt;/p&gt;' in t or '&lt;br' in t or '&lt;b&gt;' in t) and re.search(r'\b(?:web|version|systems?|ibm|linux|pc|dvd|video|generation|service)\b', t):
        return 3
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_sports_team_league, lf_business_finance_signals, lf_world_disaster_detention, lf_tech_digital_media, lf_tech_science_research, lf_world_diplomacy_conflict, lf_business_corporate_actions, lf_sports_roster_gameplay, lf_tech_gaming_disc_html]
