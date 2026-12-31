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
    if re.search(r"\b(killed|murder|murdered|arrested|rape|attacks?|bombing|protest|protesters|unrest|crisis|missiles?|nuclear|troops|militants?|refugees?|border|sanctions|airstrikes?|terroris\w*|rights|clashes|violence)\b", t):
        return 0
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_tech_platform_lex, lf_business_workforce_lex, lf_world_security_lex, lf_business_founder_pattern, lf_world_authority_pattern]
