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
    import re
    t = text.lower()
    if not re.search(r"\b(?:nfl|nba|mlb|nhl|olympics?|world cup|super bowl|world series|grand slam|playoffs)\b", t):
        return ABSTAIN
    distract = r"\b(?:hacking|hackers?|cyber|tweeting|texting|smartphones?|apps?|software|internet|online|digital|astronauts?|spacecraft|nasa|space|advertis\w*|ads?|marketers?|marketing|sponsors?|unions?|workers?|working class|wages|revenue|profits?|stocks?|sales|brands?|earthquake|flood|victims?|refugees?|humanitarian)\b"
    if len(re.findall(distract, t)) >= 2:
        return ABSTAIN
    return 1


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




def lf_tech_platform_lex(text):
    import re
    t = text.lower()
    strong = r"\b(facebook|google|twitter|instagram|youtube|apple|microsoft|amazon|internet|online|social media|smartphones?|apps?|software|algorithm|cyber|hacking|hackers?|privacy|technology|artificial intelligence|robots?|science|scientists?|nasa|spacecraft|mars|ancient|species|fossils?|dna|genome|brain|neuroscience|climate|universe|physics|chemistry|biology|discovery|devices?|gadgets?|tablets?|laptops?|digital|websites?|platforms?)\b"
    weak = r"\b(studies|study|research|users?|phone|phones|camera|screen|battery|electric|innovation|engineers?|data|computers?|moon|earth|space|museum|experiment|tests?)\b"
    noise = r"\b(lebron|nba|nfl|touchdown|quarterback|coach|president|korea|business|company|stocks?|jobs|election|senate)\b"
    s = len(re.findall(strong, t)) * 2 + len(re.findall(weak, t))
    n = len(re.findall(noise, t))
    if s >= 4 and s >= 2 * n + 2:
        return 3
    return -1

def lf_business_workforce_lex(text):
    import re
    t = text.lower()
    strong = r"\b(business|businesses|company|companies|corporate|corporation|startups?|entrepreneurs?|founders?|marketing|employees?|workers?|workforce|retail|brands?|customers?|revenue|profits?|investors?|economy|economic|wall st|small business|workplace|job market|stock market|manufacturers?|employers?|layoffs?|hiring|wages|salary|salaries)\b"
    weak = r"\b(jobs?|managers?|executives?|career|taxes|tax|products?|consumers?|markets?|industry|deal|firms?|pay|benefits?|sales|funding|investment|prices|costs|labor|hired|clients?|contract)\b"
    noise = r"\b(lebron|touchdown|quarterback|nba|nfl|playoffs?|coach|missiles?|north korea|nuclear|parliament|facebook|google|smartphone|nasa|brain|species)\b"
    s = len(re.findall(strong, t)) * 2 + len(re.findall(weak, t))
    n = len(re.findall(noise, t))
    if s >= 4 and s >= 2 * n + 2:
        return 2
    return -1

def lf_world_security_lex(text):
    import re
    t = text.lower()
    strong = r"\b(north korea|kim jong|missiles?|nuclear|sanctions|united nations|state-run|rohingya|foreign minister|prime minister|treaty|embassy|troops|refugees?|ceasefire|parliament|elections?|militants?)\b"
    weak = r"\b(officials?|authorities|government|president|military|police|protests?|protesters?|arrested|rights|killed|attacks?|border|leader|amid|minister)\b"
    noise = r"\b(lebron|touchdown|quarterback|dunk|playoffs?|nba|nfl|roster|coach|earnings|stocks?|revenue|startup|smartphone|gadget|laptop)\b"
    s = len(re.findall(strong, t)) * 2 + len(re.findall(weak, t))
    n = len(re.findall(noise, t))
    if s >= 3 and s >= 2 * n:
        return 0
    return -1

def lf_business_founder_pattern(text):
    import re
    t = text.lower()
    if re.search(r"\bwomen in business\b|\bin business\b\s*:|\bq\s*&\s*a with\b", t):
        return 2
    if re.search(r"\b(founder|co-founder|founded|launched|startups?|entrepreneur|small business owner|sole owner|sole-owner|managing director)\b", t) and re.search(r"\b(business|company|ltd|limited|inc|llp|group|firm|enterprise|brand|agency|council)\b", t):
        return 2
    return -1

def lf_world_authority_pattern(text):
    import re
    t = text.lower()
    if not re.search(r"\b(authorities|officials?|police|government|ministry|spokesman|spokeswoman|state-run|prosecutors|officers|agency)\b", t):
        return -1
    if not re.search(r"\b(killed|murder|murdered|arrested|rape|attacks?|bombing|protest|protesters|unrest|crisis|missiles?|nuclear|troops|militants?|refugees?|border|sanctions|airstrikes?|terroris\w*|rights|clashes|violence)\b", t):
        return -1
    hard_geo = re.search(r"\b(military|troops?|militants?|insurg\w*|refugees?|border|sanctions|airstrikes?|drone|missiles?|nuclear|coup|war|invasion|occupation|ceasefire|terroris\w*|killed|general|jihad\w*|bombing)\b", t)
    if not hard_geo:
        if re.search(r"\b(apple|iphone|ipad|android|software|cyber\w*|ransomware|hacking|hackers?|malware|computers?|internet|online|data|encryption|privacy|devices?|networks?|technology)\b", t):
            return -1
        if re.search(r"\b(tax|taxes|hiring|economy|economic|business|companies|company|jobs|market|markets|stocks?|finance|bank|banks|investment|trade|budget|wages|labor|mortgage|foreclosure|fraud|sales|revenue|profit)\b", t):
            return -1
        if re.search(r"\b(nfl|nba|mlb|nhl|football|basketball|baseball|soccer|athlete|player|coach|quarterback|touchdown|olympics?|world cup)\b", t):
            return -1
    return 0



def lf_business_money_market_lex(text):
    import re
    t = text.lower()
    biz_terms = ['money', 'income', 'salary', 'wages', 'savings', 'debt', 'credit', 'budget', 'invest', 'investing', 'investment', 'retirement', 'insurance', 'loan', 'loans', 'mortgage', 'tax', 'taxes', 'spending', 'shopping', 'discount', 'price', 'prices', 'cost', 'costs', 'cheap', 'affordable', 'bank', 'banks', 'financial', 'economy', 'economic', 'market', 'markets', 'stock', 'stocks', 'profit', 'profits', 'revenue', 'sales', 'retail', 'customer', 'customers', 'consumer', 'consumers', 'product', 'products', 'company', 'companies', 'corporate', 'corporation', 'business', 'businesses', 'startup', 'startups', 'entrepreneur', 'entrepreneurs', 'industry', 'trade', 'tariff', 'tariffs', 'jobs', 'workers', 'hiring', 'layoffs', 'factory', 'manufacturing']
    world_terms = ['president', 'government', 'minister', 'authorities', 'officials', 'military', 'troops', 'refugees', 'election', 'parliament', 'killed', 'murder', 'attack', 'war', 'conflict', 'earthquake', 'flood']
    sports_terms = ['game', 'team', 'player', 'coach', 'season', 'league', 'championship', 'ncaa', 'touchdown', 'playoff', 'sports', 'fans', 'athletes']
    tech_terms = ['facebook', 'google', 'apple', 'software', 'internet', 'online', 'digital', 'smartphone', 'device', 'social media', 'website', 'cyber', 'algorithm', 'science', 'study', 'space']
    biz_hits = len(set(re.findall(r'\b(?:' + '|'.join(sorted(biz_terms, key=len, reverse=True)) + r')\b', t)))
    world_hits = len(set(re.findall(r'\b(?:' + '|'.join(sorted(world_terms, key=len, reverse=True)) + r')\b', t)))
    spo_hits = len(set(re.findall(r'\b(?:' + '|'.join(sorted(sports_terms, key=len, reverse=True)) + r')\b', t)))
    tec_hits = len(set(re.findall(r'\b(?:' + '|'.join(sorted(tech_terms, key=len, reverse=True)) + r')\b', t)))
    if world_hits >= 2 or spo_hits >= 2 or tec_hits >= 2:
        return -1
    if re.search(r'\b(?:science|scientists|study|studies|research|nasa|space)\b', t) and biz_hits < 3:
        return -1
    if biz_hits >= 2:
        return 2
    return -1

def lf_world_geo_governance_lex(text):
    import re
    t = text.lower()
    gov_terms = ['government', 'president', 'prime minister', 'foreign minister', 'minister', 'parliament', 'election', 'authorities', 'officials', 'diplomatic', 'diplomat', 'international', 'united nations', 'security council', 'summit', 'treaty', 'sanctions', 'troops', 'military', 'ambassador', 'leader', 'leaders', 'countries', 'nation']
    geo_terms = ['korea', 'syria', 'india', 'israel', 'israeli', 'pakistan', 'iraq', 'iran', 'afghanistan', 'china', 'russia', 'ukraine', 'egypt', 'brazil', 'qatar', 'qatari', 'europe', 'asia', 'africa', 'middle east', 'latin america']
    inc_terms = ['killed', 'murder', 'violence', 'attack', 'bombing', 'earthquake', 'flood', 'refugees', 'crisis', 'protest', 'war', 'conflict', 'disaster', 'rescue', 'casualties', 'famine', 'outbreak', 'explosion', 'shooting', 'hostage', 'flames', 'fire']
    biz_terms = ['company', 'companies', 'corporate', 'business', 'financial', 'market', 'stock', 'revenue', 'profit', 'sales', 'startup', 'entrepreneur', 'bank', 'economy', 'investor', 'customers', 'workers', 'jobs', 'tax', 'retail', 'consumer']
    sports_terms = ['game', 'team', 'player', 'coach', 'season', 'league', 'championship', 'ncaa', 'touchdown', 'playoff', 'sports', 'fans', 'athletes']
    tech_terms = ['facebook', 'google', 'apple', 'software', 'internet', 'online', 'digital', 'smartphone', 'device', 'social media', 'website', 'cyber', 'algorithm', 'app']
    gov_hits = len(set(re.findall(r'\b(?:' + '|'.join(sorted(gov_terms, key=len, reverse=True)) + r')\b', t)))
    geo_hits = len(set(re.findall(r'\b(?:' + '|'.join(sorted(geo_terms, key=len, reverse=True)) + r')\b', t)))
    inc_hits = len(set(re.findall(r'\b(?:' + '|'.join(sorted(inc_terms, key=len, reverse=True)) + r')\b', t)))
    biz_hits = len(set(re.findall(r'\b(?:' + '|'.join(sorted(biz_terms, key=len, reverse=True)) + r')\b', t)))
    spo_hits = len(set(re.findall(r'\b(?:' + '|'.join(sorted(sports_terms, key=len, reverse=True)) + r')\b', t)))
    tec_hits = len(set(re.findall(r'\b(?:' + '|'.join(sorted(tech_terms, key=len, reverse=True)) + r')\b', t)))
    if biz_hits >= 2 or spo_hits >= 2 or tec_hits >= 2:
        return -1
    if gov_hits >= 2 and (geo_hits >= 1 or inc_hits >= 1):
        return 0
    if gov_hits >= 1 and inc_hits >= 2:
        return 0
    if inc_hits >= 2 and geo_hits >= 1:
        return 0
    if gov_hits >= 1 and geo_hits >= 1 and inc_hits >= 1:
        return 0
    return -1

def lf_sci_study_discovery_lex(text):
    import re
    t = text.lower()
    strong = ['new study', 'study suggests', 'study shows', 'study finds', 'research shows', 'research suggests', 'new research', 'new research shows', 'new study suggests', 'scientists', 'scientific study', 'discovered', 'discovery', 'discoveries', 'ancient', 'species', 'fossil', 'evolution', 'dna', 'brain', 'nasa', 'astronomers', 'planet', 'galaxy', 'universe', 'neuroscience', 'biologists', 'archaeologists', 'prehistoric']
    weak = ['space', 'earth', 'humans', 'museum', 'science', 'animals', 'animal', 'insects', 'spiders', 'biology', 'university']
    business_terms = ['career', 'job', 'jobs', 'workplace', 'boss', 'manager', 'employee', 'productivity', 'success', 'attitude', 'conference', 'conferences', 'goals', 'skills', 'leadership', 'money', 'salary', 'debt', 'budget', 'investing', 'customers', 'company', 'companies', 'business']
    sports_terms = ['game', 'team', 'player', 'coach', 'season', 'league', 'championship', 'ncaa', 'touchdown', 'playoff', 'sports', 'fans', 'athletes']
    strong_pat = r'\b(?:' + '|'.join(w.replace(' ', r'\s+') for w in sorted(strong, key=len, reverse=True)) + r')\b'
    weak_pat = r'\b(?:' + '|'.join(w.replace(' ', r'\s+') for w in sorted(weak, key=len, reverse=True)) + r')\b'
    biz_pat = r'\b(?:' + '|'.join(w.replace(' ', r'\s+') for w in sorted(business_terms, key=len, reverse=True)) + r')\b'
    spo_pat = r'\b(?:' + '|'.join(w.replace(' ', r'\s+') for w in sorted(sports_terms, key=len, reverse=True)) + r')\b'
    strong_hits = len(set(re.findall(strong_pat, t)))
    weak_hits = len(set(re.findall(weak_pat, t)))
    biz_hits = len(set(re.findall(biz_pat, t)))
    spo_hits = len(set(re.findall(spo_pat, t)))
    if biz_hits >= 2 or spo_hits >= 2:
        return -1
    if strong_hits >= 2 or (strong_hits >= 1 and weak_hits >= 1):
        return 3
    return -1

def lf_business_career_selfhelp_lex(text):
    import re
    t = text.lower()
    core = ['career', 'careers', 'job', 'jobs', 'workplace', 'boss', 'manager', 'managers', 'employee', 'employees', 'coworker', 'coworkers', 'resume', 'interview', 'interviews', 'salary', 'promotion', 'productivity', 'professional', 'networking', 'mentorship', 'leadership', 'skills', 'conference', 'conferences', 'hiring', 'recruit', 'recruiting', 'freelance', 'freelancer', 'entrepreneur', 'entrepreneurs', 'startup', 'startups', 'small business', 'small businesses', 'work-life', 'office', 'goals', 'habits', 'mindset', 'motivation', 'attitude', 'success', 'successful', 'time management', 'teamwork']
    sports_strong = ['coach', 'player', 'athletes', 'ncaa', 'touchdown', 'playoff', 'championship', 'league', 'season']
    sports_terms = ['game', 'team', 'fans', 'sports']
    tech_terms = ['facebook', 'google', 'apple', 'software', 'internet', 'online', 'digital', 'smartphone', 'device', 'social media', 'website', 'cyber', 'algorithm']
    world_strong = ['government', 'minister', 'parliament', 'military', 'troops', 'refugees', 'election', 'authorities', 'officials', 'president']
    core_hits = len(set(re.findall(r'\b(?:' + '|'.join(sorted(core, key=len, reverse=True)) + r')\b', t)))
    spo_strong_hits = len(set(re.findall(r'\b(?:' + '|'.join(sorted(sports_strong, key=len, reverse=True)) + r')\b', t)))
    spo_hits = len(set(re.findall(r'\b(?:' + '|'.join(sorted(sports_terms, key=len, reverse=True)) + r')\b', t)))
    tec_hits = len(set(re.findall(r'\b(?:' + '|'.join(sorted(tech_terms, key=len, reverse=True)) + r')\b', t)))
    world_hits = len(set(re.findall(r'\b(?:' + '|'.join(sorted(world_strong, key=len, reverse=True)) + r')\b', t)))
    if spo_strong_hits >= 1 or spo_hits >= 2 or tec_hits >= 2 or world_hits >= 2:
        return -1
    if spo_hits >= 1 and core_hits < 3:
        return -1
    if tec_hits >= 1 and core_hits < 3:
        return -1
    if core_hits >= 2:
        return 2
    return -1



def lf_world_intl_affairs_lex(text):
    import re
    t = text.lower()
    countries = r"\b(?:afghanistan|pakistan|india|china|chinese|japan|korea|korean|russia|russian|ukraine|syria|syrian|iraq|iran|israel|israeli|palestinian|gaza|egypt|libya|turkey|yemen|venezuela|cuba|mexico|canada|britain|british|france|french|germany|german|europe|european|africa|african|nigeria|kenya|somalia|myanmar|thailand|philippines|indonesia|malaysia|saudi|qatar)\b"
    govs = r"\b(?:government|president|prime minister|minister|foreign ministry|diplomat|diplomatic|embassy|sanctions|treaty|parliament|election|opposition|authorities|military|troops|war|ceasefire|refugee|refugees|border|human rights|killed|leader|officials)\b"
    n_country = len(re.findall(countries, t))
    n_gov = len(re.findall(govs, t))
    if n_country >= 1 and n_gov >= 1 and (n_country + n_gov >= 3 or n_gov >= 2):
        return 0
    if n_country >= 2:
        return 0
    return -1

def lf_sci_earth_study_lex(text):
    import re
    t = text.lower()
    sci = r"\b(?:study|studies|scientists|science|space|nasa|moon|earth|planet|mars|galaxy|universe|asteroid|comet|ocean|climate|species|ancient|fossil|dinosaur|dna|genes|gene|brain|behavior|bacteria|evolution|gravity|solar|telescope|ecosystem|ecosystems|wildlife|biology|physics|chemistry)\b"
    n_sci = len(re.findall(sci, t))
    if n_sci >= 2:
        return 3
    if re.search(r"\b(?:new study|study shows|study finds|study found|scientists say|according to a study|new research|scientists found)\b", t) and n_sci >= 1:
        return 3
    return -1

def lf_world_rights_detention_lex(text):
    import re
    t = text.lower()
    rights = r"\b(?:human rights|political prisoner|freedom of speech|freedom of expression|censorship|crackdown|dissident|activist|refugee|refugees|asylum|exiled|in exile|detained|imprisoned|jailed|held by|condemns|condemned|persecution|oppression|nobel peace prize)\b"
    geo = r"\b(?:china|chinese|russia|russian|syria|syrian|iran|iranian|north korea|korea|government|authorities|regime|country|leader|president|minister|prison|police)\b"
    n_rights = len(re.findall(rights, t))
    n_geo = len(re.findall(geo, t))
    if n_rights >= 1 and n_geo >= 1:
        if n_rights >= 2 or n_geo >= 2:
            return 0
        if re.search(r"\b(?:human rights|political prisoner|refugee|exiled|detained|imprisoned|jailed|condemns|nobel peace prize)\b", t):
            return 0
    return -1

def lf_business_consumer_retail_lex(text):
    import re
    t = text.lower()
    retail = r"\b(?:retail|retailer|store|stores|chain|brand|brands|supermarket|grocery|restaurant|menu|product|products|customer|customers|consumer|consumers|shopper|shoppers|price|prices|sale|sales|subscription|recall|lawsuit|sued|settlement|merger|acquisition|buyout|advertising|marketing|coupon|discount|delivery|franchise|packaging)\b"
    context = r"\b(?:company|companies|business|corporate|firm|industry|market|revenue|profit|shares|investors|workers|employees|executive|tax|fee|fees|charge|charges)\b"
    n_retail = len(re.findall(retail, t))
    n_context = len(re.findall(context, t))
    if n_retail >= 2 and n_context >= 1:
        return 2
    if re.search(r"\b(?:class[- ]action lawsuit|price hike|customer service|retail chain|grocery chain|product recall)\b", t) and n_context >= 1:
        return 2
    if n_retail >= 3:
        return 2
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_tech_platform_lex, lf_business_workforce_lex, lf_world_security_lex, lf_business_founder_pattern, lf_world_authority_pattern, lf_business_money_market_lex, lf_world_geo_governance_lex, lf_sci_study_discovery_lex, lf_business_career_selfhelp_lex, lf_world_intl_affairs_lex, lf_sci_earth_study_lex, lf_world_rights_detention_lex, lf_business_consumer_retail_lex]
