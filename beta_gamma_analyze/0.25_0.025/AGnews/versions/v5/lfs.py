"""AGnews 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_world_politics(text):
    import re
    text = text.lower()
    if not re.search(r'\b(?:president|prime minister|parliament|elections?|diplomats?|united nations)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:budget|tax(?:es)?|trade agreement|free trade|deficit|welfare|shares?|stocks?|earnings|revenue|profits?|company|corp|inc\.|ceo|chief executive|contract|acquir(?:ed|es|ing|sition)|merger|investors?|coach|basketball|baseball|football)\b', text):
        if not re.search(r'\b(?:election|diplomat|united nations|war|conflict|military|sanctions|treaty|summit)\b', text):
            return ABSTAIN
    return 0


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
    t = text.lower()
    tech = r'\b(?:software|computer|computers|internet|cybersecurity|operating system|search engine|microchip|semiconductors?)\b'
    biz = r'\b(shares?|stocks?|revenue|revenues|earnings|profits?|quarter|quarterly|brokerage|investors?|dividend|takeover|bids?|merger|acquisition|sales|estimates|orders|demand|dow jones|nasdaq|wall street|markets?)\b'
    if not re.search(tech, t):
        return ABSTAIN
    if len(re.findall(biz, t)) >= 2:
        return ABSTAIN
    return 3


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

def lf_business_corporate_action(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:acquisition|merger|buyout|dividend|ipo|hostile takeover|takeover bid|board of directors|chief executive)\b', t):
        if re.search(r'\b(?:rebels|militia|fighters|insurgents|troops|town|city|province|region)\b', t) and not re.search(r'\b(?:shares|stock|company|corp|investor|bid)\b', t):
            return -1
        return 2
    if re.search(r'\btakeover\b', t) and re.search(r'\b(?:company|corp|shares|stock|bid|board)\b', t):
        return 2
    if re.search(r'\bquarterly\s+(?:earnings|profit|results|report|revenue)\b', t) or re.search(r'\bstake\s+in\b', t):
        return 2
    terms = ['shares', 'profit', 'revenue', 'earnings', 'sales', 'stake', 'analyst']
    n = 0
    for w in terms:
        if w in t:
            n += 1
    if n >= 3 and re.search(r'\b(?:company|corp|inc|ltd|firm|investor|stock|market|billion|million|quarter)\b', t):
        return 2
    return -1



def lf_sports_game_report(text):
    import re
    t = text.lower()
    strong = ["points","scored","victory","coach","coaches","season","league","win","won","winning","defeated","beat","game-winning","touchdown","home run","goal","goals","rebounds","assists","quarterback","pitcher","manager","roster","playoff","playoffs","inning","innings","nfl","nba","mlb","nhl"]
    team_terms = ["team","teams","game","games","night","sports","football","basketball","baseball","hockey","tennis","golf","scores","scoring","athlete","athletes","mets","yankees","red sox","sox","cubs","dodgers","lakers","knicks"]
    s = sum(1 for w in strong if re.search(r'\b' + w + r'\b', t))
    tm = sum(1 for w in team_terms if re.search(r'\b' + w + r'\b', t))
    if s >= 2:
        return 1
    if s >= 1 and tm >= 2:
        return 1
    if re.search(r'\b\d+\s+points\b', t) or "victory over" in t:
        return 1
    if "scored" in t and ("game" in t or "season" in t):
        return 1
    return -1

def lf_scitech_digital_products(text):
    import re
    t = text.lower()
    strong = ["microsoft","nintendo","linux","open-source","open source","web","website","websites","browser","search engine","download","downloads","video game","video games","mobile phone","mobile phones","cell phone","cell phones","handheld","handset","dvd","hd dvd","blu-ray","wireless","broadband","processor","console","gadget","gadgets","windows","version","users","online","digital","device","devices","email","spam","domain","html","xml"]
    context = ["technology","tech","hardware","phone","phones","sony","toshiba","intel","apple","google","yahoo","aol","ibm","chip","chips","network","networks","service","services","data","system","systems","screen","screens","music","camera","cameras"]
    s = sum(1 for w in strong if re.search(r'\b' + w + r'\b', t))
    c = sum(1 for w in context if re.search(r'\b' + w + r'\b', t))
    if s >= 2:
        return 3
    if s >= 1 and c >= 2:
        return 3
    if re.search(r'\bvideo games?\b', t) and c >= 1:
        return 3
    return -1

def lf_business_finance_lexicon(text):
    import re
    t = text.lower()
    strong = ["prices","price","shares","stock","stocks","sales","percent","billion","million","bankruptcy","investor","investors","profit","profits","revenue","revenues","earnings","merger","acquisition","acquire","acquired","dividend","dow","nasdaq","wall street","chief executive","retail sales","consumer confidence","unemployment","inflation","interest rates","central bank","trading","exports","imports"]
    weak = ["company","companies","corporate","market","markets","economy","economic","retail","retailer","retailers","consumer","consumers","deal","trade","factory","manufacturing","business","industry"]
    s = sum(1 for w in strong if re.search(r'\b' + w + r'\b', t))
    wcnt = sum(1 for w in weak if re.search(r'\b' + w + r'\b', t))
    if s >= 2:
        return 2
    if s >= 1 and wcnt >= 2:
        return 2
    return -1

def lf_business_retail_consumer(text):
    import re
    t = text.lower()
    core = ["holiday shopping","shopping season","retail sales","retail indices","consumer confidence","shoppers","shopper","retailer","retailers","retail","chain store","department store","e-commerce","online retail","thanksgiving weekend","holiday season","discount","merchandise","inventory","store sales","consumer spending","retail chain"]
    context = ["sales","percent","company","consumer","consumers","market","index","indices","revenue","profit","billion","million","spending","prices","economy","economic","holiday","weekend"]
    c = sum(1 for w in core if re.search(r'\b' + w + r'\b', t))
    x = sum(1 for w in context if re.search(r'\b' + w + r'\b', t))
    if c >= 2:
        return 2
    if c >= 1 and x >= 2:
        return 2
    return -1



def lf_world_disaster_casualties(text):
    import re
    t = text.lower()
    disaster = r'\b(killed|death toll|blast|explosion|flood|floods|typhoon|earthquake|mine|miners|rescuers|bodies|decapitated|casualties|wounded|injured|landslide|derailment)\b'
    hits = set(re.findall(disaster, t))
    if len(hits) >= 2:
        return 0
    if re.search(r'\b(killed|blast|explosion|flood|typhoon|earthquake|rescuers|bodies)\b', t) and re.search(r'\b(police|officials|military|forces|government|minister|rescue|province|region)\b', t):
        return 0
    return -1

def lf_scitech_gaming_network(text):
    import re
    t = text.lower()
    gaming = r'(video[- ]?game|video games|gaming|game console|console maker|playstation|xbox|nintendo|handheld game|game title|game industry|game developer)'
    network = r'(3g|third generation|mobile network|wireless network|broadband|telecom|telecommunications|network operator|handset|next-generation network|high-speed network|mobile phone maker)'
    if re.search(gaming, t) or re.search(network, t):
        return 3
    return -1

def lf_business_macro_energy_cues(text):
    import re
    t = text.lower()
    cues = ['mortgage', 'mortgages', 'home sales', 'housing', 'refinanc', 'interest rate', 'federal reserve', 'inflation', 'crude oil', 'oil prices', 'barrel', 'refinery', 'airline', 'airways', 'jet fuel', 'unemployment', 'layoffs', 'retail sales', 'consumer confidence', 'trade deficit', 'economic growth', 'bankruptcy', 'securities', 'regulators']
    count = 0
    for c in cues:
        if c in t:
            count += 1
    if count >= 2:
        return 2
    if re.search(r'\b(oil|crude|airline|airways|mortgage|inflation|unemployment|bankruptcy)\b', t) and re.search(r'\b(prices?|rates?|fell|rose|grew|declined|economy|market|financial|billion|million)\b', t):
        return 2
    return -1

def lf_business_fda_regulatory(text):
    import re
    t = text.lower()
    strong = r'(food and drug administration|drug safety|drug approval|prescription drug|clinical trial|drugmaker|pharmaceutical|antitrust|consumer product safety)'
    if re.search(strong, t):
        return 2
    weak = 0
    for c in ['fda', 'drug', 'regulator', 'regulators', 'safety', 'agency', 'monitor', 'approval', 'medicine', 'medical']:
        if c in t:
            weak += 1
    if weak >= 3:
        return 2
    return -1

def lf_business_deal_activity(text):
    import re
    t = text.lower()
    deal = r'\b(acquir(?:e|ed|ing|es)|acquisition|merger|buyout|takeover|stake|to buy|purchase|joint venture|divest|sell off|bidding)\b'
    money = r'\b(billion|million|company|corp|inc|ltd|shares|shareholders|investors|pipeline|unit|firm|deal|reuters)\b'
    if re.search(deal, t) and re.search(money, t):
        return 2
    return -1



def lf_world_diplomacy_conflict(text):
    import re
    t = text.lower()
    if re.search(r'\b(foreign minister|government officials?|ambassador|diplomat|peace talks|summit|treaty|sanctions|human rights|international court|united nations|security council|military|troops|insurgents|militants|killed|bombing)\b', t):
        if re.search(r'\b(team|game|coach|season|league|cup|football|basketball|baseball|player|players|sports)\b', t):
            return -1
        return 0
    return -1

def lf_scitech_nature_signals(text):
    import re
    t = text.lower()
    if re.search(r'\b(researchers?|astronomers?|telescope|orbit|satellite|planet|species|genome|gene|dna|climate|earthquake|volcano|crater|magnitude|fossil|virus|cells?|moon|mars|spacecraft|space|universe|experiment)\b', t):
        return 3
    return -1

def lf_scitech_media_telecom(text):
    import re
    t = text.lower()
    if '&lt;strong&gt;' in t or '<strong>' in t:
        return 3
    product = re.search(r'\b(online|web|website|music|video|broadband|wireless|mobile|cell phone|telecom|telecommunications?|cable|television|digital|streaming|download|gadget|device|network)\b', t)
    context = re.search(r'\b(media|service|technology|users?|subscribers?|launch|subscription|provider|platform)\b', t)
    if product and context:
        return 3
    return -1

def lf_business_legal_distress(text):
    import re
    t = text.lower()
    legal = re.search(r'\b(bankruptcy|bankrupt|lawsuit|sued|regulators?|investigation|antitrust|settlement|fraud|liquidation|creditors|chapter 11)\b', t)
    corp = re.search(r'\b(company|corp|firm|insurance|financial|bank|securities|shares|stock|revenue|profit|sales|debt|financing|billion|million|dollar)\b', t)
    if legal and corp:
        return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_business_corporate_action, lf_sports_game_report, lf_scitech_digital_products, lf_business_finance_lexicon, lf_business_retail_consumer, lf_world_disaster_casualties, lf_scitech_gaming_network, lf_business_macro_energy_cues, lf_business_fda_regulatory, lf_business_deal_activity, lf_world_diplomacy_conflict, lf_scitech_nature_signals, lf_scitech_media_telecom, lf_business_legal_distress]
