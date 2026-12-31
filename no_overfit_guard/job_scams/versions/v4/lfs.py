"""英文招聘广告的初始规则。正常职位为 0，疑似诈骗职位为 1。"""

ABSTAIN = -1


def lf_daily_cash_promise(text):
    """承诺每天轻松赚取数百元现金。"""
    import re
    if re.search(r"\b(?:earn|make|get paid)\b.{0,20}[$£€]\s*\d{3,}\b.{0,30}"
                 r"\b(?:per day|a day|daily)\b", text.lower()):
        return 1
    return ABSTAIN





def lf_no_fee_pitch(text):
    """用零启动费用和低门槛吸引应聘者。"""
    import re
    text = text.lower()
    no_fee = re.search(r"\b(?:(?:no|zero) start[- ]?up fees?|never any fees|free to start)\b", text)
    if no_fee and re.search(r"\b(?:no (?:any )?experience|earn|cash|own hours)\b", text):
        return 1
    return ABSTAIN


def lf_experience_requirement(text):
    """要求明确年限的相关工作经验。"""
    import re
    text = text.lower()
    if re.search(r"\b\d+\+?\s+years?['’]?\s+(?:of )?(?:relevant |professional )?experience\b", text):
        return 0
    return ABSTAIN


def lf_software_stack(text):
    """软件开发岗位列出具体语言或技术栈。"""
    import re
    text = text.lower()
    if re.search(r"\b(?:developer|engineer|programmer|software development)\b", text) and re.search(
        r"\b(?:javascript|python|java|ruby|php|mysql|linux|html|css)\b", text
    ):
        return 0
    return ABSTAIN







def lf_new_role_development_nonscam(text):
    t = text.lower()
    pos = ["join our team", "join us", "our team", "growing", "looking for", "we're looking", "responsibilities", "qualifications", "you'll", "product", "design", "develop", "development", "collaborate", "benefits", "health", "vacation", "work/life", "life/work", "opportunity", "customer", "business", "company", "role", "management", "skills", "experience", "marketing", "content", "creative", "campaign", "brand", "engineer", "software", "data", "sales"]
    neg = ["guaranteed", "no experience", "earn up to", "weekly pay", "cash", "unlimited", "get rich", "work from home", "make money", "passive income", "corporate overview", "equal opportunity", "approximately", "countries", "our people", "oil and gas", "data entry clerk", "other duties as assigned", "needed!"]
    p = sum(1 for w in pos if w in t)
    n = sum(1 for w in neg if w in t)
    if p >= 5 and n == 0:
        return 0
    if p >= 7 and n <= 1:
        return 0
    return -1

def lf_new_corp_boilerplate_scam(text):
    t = text.lower()
    boiler = ["corporate overview", "approximately", "employees in", "people in", "countries", "global provider", "equal opportunity", "why choose", "world-class", "industry leader", "our values", "our people", "our vision", "mission", "passion", "common purpose", "global company", "leading provider", "products, systems and services", "oil and gas", "industry engineering"]
    concrete = ["years of experience", "years experience", "bachelor", "master", "proficiency", "qualifications", "requirements", "responsibilities", "skills", "salary", "benefits", "join our team", "looking for", "how to apply", "apply now"]
    b = sum(1 for w in boiler if w in t)
    c = sum(1 for w in concrete if w in t)
    if b >= 3 and c <= 2:
        return 1
    if b >= 4 and c <= 3:
        return 1
    return -1

def lf_new_clerical_vague_scam(text):
    import re
    t = text.lower()
    vague = ["performs other duties as assigned", "other duties as assigned", "as needed", "answer telephone", "answer incoming calls", "answers incoming calls", "answer all incoming", "greet visitors", "greets visitors", "take messages", "direct calls", "transfer and screen calls", "file, fax", "file correspondence", "data entry", "administrative assistant", "receptionist", "front desk", "office supplies", "schedule appointments"]
    concrete = ["years of experience", "years experience", "bachelor", "degree", "proficiency", "qualifications", "requirements", "responsibilities include", "salary", "benefits", "join our team", "looking for", "client location", "safety", "quality standards", "team lead", "coordinate work", "management", "develop", "software", "technical"]
    v = sum(1 for w in vague if w in t)
    c = sum(1 for w in concrete if w in t)
    slash_title = bool(re.search(r"(?:clerk|assistant|receptionist|data entry|admin)[^.!?]{0,50}/[^.!?]{0,80}(?:assistant|receptionist|clerk|data entry|admin|payroll)", t))
    urgent = "needed!" in t or "immediate" in t
    if v >= 3 and c <= 1:
        return 1
    if (slash_title or urgent) and v >= 2 and c <= 1:
        return 1
    return -1

def lf_new_slash_title_scam(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:data entry|administrative|admin|office|customer service|receptionist|payroll|pay roll|clerk|assistant)\b(?:\s*/\s*[a-z][a-z\s]{1,20}){2,}", t):
        return 1
    if re.search(r"(?:administartive|receiptionist|assistence|asistance|secretery|administative)", t):
        return 1
    if "needed!" in t and re.search(r"data entry|administrative|receptionist|clerk|assistant", t):
        return 1
    return -1



def lf_lex_scam_promise_vs_concrete(text):
    import re
    t = text.lower()
    scam = ["work from home", "no experience", "no experience necessary", "weekly pay", "paid weekly", "earn extra", "extra money", "unlimited income", "immediate start", "start immediately", "immediate openings", "flexible hours", "part time", "full time", "data entry", "customer service", "administrative assistant", "receptionist", "payroll", "no fee", "no cost", "training provided", "motivated individuals", "multiple positions", "apply today", "opportunity", "benefits include", "vacation time", "sick leave", "401k", "earn up to", "guaranteed"]
    legit = ["bachelor", "master", "degree", "years of experience", "years experience", "certification", "license", "requirements", "qualifications", "responsibilities include", "reports to", "department", "software", "sql", "python", "excel", "microsoft", "team", "maintain", "perform", "provide", "support", "customer care", "supervisor", "schedule", "salary range", "equal opportunity", "eeo", "compliance", "safety", "procedures", "training department", "performance", "quality"]
    sc = sum(t.count(w) for w in scam)
    lg = sum(t.count(w) for w in legit)
    if sc >= 4 and lg <= 2 and sc - lg >= 3:
        return 1
    return -1

def lf_struct_concrete_duties_nonscam(text):
    import re
    t = text.lower()
    loc = re.search(r'(will be based in|located in|reports to|department:|job title:|position:)', t)
    duties = re.search(r'(responsibilities|essential (job )?functions|duties|perform .{0,60}(work|activities|tasks|service)|maintain .{0,50}(standards|records|equipment|inventory)|provide .{0,50}(support|service)|sort and deliver|make ready|diagnose|troubleshoot)', t)
    anchor = sum(1 for w in ["experience", "team", "customer", "service", "maintain", "perform", "provide", "support", "training", "safety", "quality", "schedule", "equipment", "records", "procedures", "company", "supervisor", "requirements", "ability"] if w in t)
    scam = re.search(r'(work from home|no experience necessary|earn (up to|\$)|wire transfer|money order|processing fee|registration fee|guaranteed|envelope stuffing|mystery shopper)', t)
    if loc and duties and anchor >= 7 and not scam:
        return 0
    return -1



def lf_nonscam_apprenticeship_scheme(text):
    import re
    t = text.lower()
    pats = [r"16\s*-\s*18 year olds", r"national apprenticeship scheme",
            r"apprenticeship", r"school leavers"]
    if not any(re.search(p, t) for p in pats):
        return -1
    support = ["nvq", "permanent position", "role will involve", "government funding",
               "ideal candidates", "training", "career-minded", "career minded",
               "apply now", "opportunity"]
    if sum(1 for k in support if k in t) < 3:
        return -1
    return 0

LFS = [lf_daily_cash_promise, lf_no_fee_pitch, lf_experience_requirement, lf_software_stack, lf_new_role_development_nonscam, lf_new_corp_boilerplate_scam, lf_new_clerical_vague_scam, lf_new_slash_title_scam, lf_lex_scam_promise_vs_concrete, lf_struct_concrete_duties_nonscam, lf_nonscam_apprenticeship_scheme]
