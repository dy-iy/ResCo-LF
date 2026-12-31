"""英文招聘广告的初始规则。正常职位为 0，疑似诈骗职位为 1。"""

ABSTAIN = -1


def lf_daily_cash_promise(text):
    """承诺每天轻松赚取数百元现金。"""
    import re
    if re.search(r"\b(?:earn|make|get paid)\b.{0,20}[$£€]\s*\d{3,}\b.{0,30}"
                 r"\b(?:per day|a day|daily)\b", text.lower()):
        return 1
    return ABSTAIN


def lf_spare_time_income(text):
    import re
    t = text.lower()
    flexible = re.search(r"\b(?:from home|at home|spare time|free time|work anytime)\b", t)
    money = re.search(r"\b(?:cash|extra income|daily pay|paid daily|easy money|start earning|weekly pay|paid weekly)\b", t)
    if not (flexible and money):
        return ABSTAIN
    if re.search(r"\b(?:commission|salary|benefits|qualifications|responsibilities|equal opportunity|sales representative|outside sales)\b", t):
        return ABSTAIN
    return 1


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


def lf_team_responsibilities(text):
    import re
    text = text.lower()
    duties = re.search(r"\b(?:responsibilities|duties|responsible for)\b", text)
    if not duties:
        return ABSTAIN
    collab = re.search(r"\b(?:work closely with|collaborate with|report(?:s|ing)? to|liaise with)\b", text)
    if not collab:
        return ABSTAIN
    scam_pitch = re.search(r"\b(?:no experience (?:necessary|required)|unlimited commission|no fees to pay|sign up today|click on|visit us at|positions? (?:is|are) open right now|only one .{0,20}position|start earning today|great opportunity|exciting challenges)\b", text)
    if scam_pitch:
        return ABSTAIN
    return 0




def lf_scam_corp_overview_lex(text):
    t = text.lower()
    head = t[:500]
    pos = ["corporate overview", "global provider", "headquartered", "employ approximately", "employees", "countries", "products, systems and services", "products systems and services", "business segments", "industry leader", "worldwide", "global company", "leading global", "founded in", "publicly traded", "combined", "operations in", "discoveries"]
    neg = ["qualifications", "requirements", "key responsibilities", "you will", "we are seeking", "years of experience", "bachelor", "salary range", "benefits include", "apply now"]
    hits = 0
    score = 0.0
    for p in pos:
        if p in head:
            hits += 1
            score += 2.0
        elif p in t:
            hits += 1
            score += 1.0
    for n in neg:
        if n in t:
            score -= 1.5
    if hits >= 2 and score >= 2.0:
        return 1
    return -1

def lf_scam_clerical_generic_lex(text):
    t = text.lower()
    cls = ["performs other duties as assigned", "other duties as assigned", "as needed", "as required", "may answer", "may be required", "answer incoming calls", "answers incoming calls", "greets visitors", "direct calls", "take messages", "sort and distribute mail", "file correspondence", "front desk", "reception area", "multitask", "multitasking", "fax", "scan", "take messages"]
    neg = ["years of experience", "years experience", "bachelor", "degree", "proven track record", "expertise", "proficiency", "certification", "knowledge of", "salary range", "qualifications", "requirements", "software", "engineering", "develop"]
    hits = 0
    for c in cls:
        if c in t:
            hits += 1
    negs = 0
    for n in neg:
        if n in t:
            negs += 1
    if hits >= 3 and hits - 1.5 * negs >= 2:
        return 1
    return -1

def lf_non_scam_team_culture_lex(text):
    t = text.lower()
    early = t[:300]
    if "corporate overview" in t or "company overview" in t or "global provider" in t:
        return -1
    pos = ["join our team", "join the team", "join us", "we are seeking", "we're looking for", "we are looking for", "fast-growing", "fast growing", "growing company", "product team", "life/work balance", "work/life balance", "health benefits", "vacation", "stock options", "equity", "direct impact", "cross-functional", "customer service", "client location", "high volume", "compliance", "safety", "guidelines", "financial results", "training", "career growth", "collaborate", "stakeholders"]
    neg = ["work from home", "no experience", "make money", "earn cash", "weekly pay", "daily pay", "urgent", "immediately", "no fee", "limited spots", "guaranteed", "easy money", "administrative assistant", "data entry", "extremely motivated", "positions available", "part-time positions"]
    strong = ["fast-growing", "fast growing", "growing company", "product team", "life/work balance", "work/life balance", "stock options", "equity", "direct impact", "cross-functional", "client location", "high volume", "compliance", "safety", "guidelines", "financial results", "training", "career growth", "collaborate", "stakeholders"]
    hits = 0
    score = 0
    for p in pos:
        if p in t:
            hits += 1
            if p in early:
                score += 2
            else:
                score += 1
    for n in neg:
        if n in t:
            score -= 2
    s = 0
    for k in strong:
        if k in t:
            s += 1
    if hits >= 3 and score >= 3 and s >= 1:
        return 0
    return -1

def lf_scam_slash_title_typo(text):
    import re
    t = text.lower()
    if re.search(r"(data entry|customer service|receptionist|administrative|admin|payroll|clerk|assistant)[a-z ]{0,20}/\s*[a-z .]{3,30}/\s*[a-z .]{3,30}", t):
        return 1
    if re.search(r"\b(administartive|asistance|assistence|receiptionist|managment|recieve|responsibilty|oppurtunity|experiance|assistence)\b", t):
        return 1
    if re.search(r"\b(needed|hiring now|urgent|immediately)\b", t) and re.search(r"part[\s-]?time.{0,40}full[\s-]?time|full[\s-]?time.{0,40}part[\s-]?time", t):
        return 1
    return -1



def lf_scam_paid_gig_lex(text):
    import re
    if not isinstance(text, str) or len(text) < 80:
        return -1
    t = text.lower()
    pos = [
        'get paid', 'paid to', 'earn money', 'make money', 'extra income',
        'supplemental income', 'spare time', 'work from home', 'work your own schedule',
        'set your own schedule', 'own schedule', 'flexible schedule', 'own hours',
        'no experience necessary', 'no experience required', 'no cost', 'free training',
        'commission based', 'commission only', 'performance bonus', 'unlimited earning',
        'quick cash', 'weekly pay', 'daily pay', 'get paid daily', 'enroll people',
        'sign up', 'start immediately', 'immediate start', 'be your own boss',
        'home based', 'affiliate', 'online submission', 'fast processing'
    ]
    neg = [
        'responsibilities', 'requirements', 'qualifications', 'equal opportunity',
        'benefits', 'salary', 'years of experience', 'bachelor', 'degree',
        'health insurance', '401(k)', 'paid time off', 'job description',
        'we offer', 'team', 'company', 'stakeholders', 'engineering', 'management'
    ]
    strong = [
        'get paid', 'paid to', 'enroll people', 'no cost', 'online submission',
        'sign up', 'commission only', 'be your own boss', 'fast processing',
        'weekly pay', 'daily pay', 'quick cash', 'unlimited earning',
        'guaranteed income'
    ]
    pos_score = 0
    for p in pos:
        c = t.count(p)
        pos_score += min(c, 3) * 2
    neg_score = 0
    for q in neg:
        c = t.count(q)
        neg_score += min(c, 3)
    n = len(t)
    tail = t[int(n * 0.7):]
    for p in pos:
        if p in tail:
            pos_score += 2
    strong_hits = sum(1 for s in strong if s in t)
    if strong_hits >= 2 and pos_score - neg_score >= 3 and pos_score >= 8:
        return 1
    if strong_hits >= 1 and pos_score >= 10 and neg_score <= 2:
        return 1
    return -1

def lf_scam_cv_email_deadline(text):
    import re
    if not isinstance(text, str) or len(text) < 40:
        return -1
    t = text.lower()
    email_cv = re.search(r'(forward|send|e-?mail|submit)\s+(your\s+|their\s+|ur\s+)?(cv|resume|curriculum vitae|application)', t) is not None
    deadline = re.search(r'(apply\s+before\s+(the\s+)?(deadline|closing\s+date)|before\s+the\s+deadline|urgent(ly)?\s+(hiring|recruitment|vacancy|application)|fast\s+processing\s+of\s+(the\s+)?application|positions?\s+(are\s+)?(limited|urgent))', t) is not None
    caps = re.findall(r'[A-Z]{4,}', text)
    caps_many = len(set(caps)) >= 5
    exclaim = text.count('!') >= 3
    if email_cv and deadline and (caps_many or exclaim):
        return 1
    if deadline and exclaim and caps_many:
        return 1
    if email_cv and caps_many and exclaim:
        return 1
    return -1

def lf_non_scam_formal_employer(text):
    import re
    if not isinstance(text, str) or len(text) < 150:
        return -1
    t = text.lower()
    strong = [
        'equal opportunity employer', 'equal employment opportunity', 'eoe',
        '401(k)', '401k', 'health insurance', 'dental insurance', 'vision insurance',
        'paid time off', 'paid vacation', 'competitive salary', 'salary commensurate',
        'benefits package', 'comprehensive benefits', 'background check', 'drug screen',
        'authorized to work', 'work authorization', 'only those selected',
        'only candidates selected', 'no phone calls', 'cover letter',
        'we are an equal opportunity'
    ]
    hits = sum(1 for p in strong if p in t)
    scam = re.search(r'(get\s+paid\s+to|apply\s+before\s+deadline|forward\s+(your\s+|their\s+)?(cv|resume)|no\s+cost|weekly\s+pay|daily\s+pay|immediate\s+start|work\s+from\s+home|commission\s+only|fast\s+processing)', t) is not None
    if hits >= 2 and not scam:
        return 0
    if hits >= 1 and re.search(r'(equal opportunity|401\(k\)|health insurance|paid time off|competitive salary|background check|drug screen|authorized to work)', t) and not scam:
        return 0
    return -1



def lf_scam_apply_link_directive(text):
    import re
    t = text.lower()
    pats = [
        r"apply\s+(?:using|via|through)\s+(?:the\s+)?(?:below\s+)?link",
        r"submit\s+your\s+application\s+via\s+this\s+link",
        r"job\s+opening\s+drop[-\s]?down",
        r"send\s+your\s+(?:latest\s+)?resume\s+in\s+ms\s+word",
        r"greetings\s+from\s+[a-z]",
        r"call\s+us\s+\+?\d",
        r"at\s+the\s+earliest\s+at\s+or\s+call",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_scam_apply_process_lex_balance(text):
    t = text.lower()
    n = len(t)
    cut = int(n * 0.6)
    scam = ["greetings from", "interested in this opportunity", "latest resume",
            "ms word format", "at the earliest", "call us", "job opening drop-down",
            "via this link", "apply using below link", "drop-down menu",
            "business consulting", "it solutions and services", "operations in",
            "full time and part-time", "please submit your application",
            "position from the job opening", "send your latest resume",
            "should you be interested"]
    ok = ["responsibilities", "qualifications", "requirements",
          "equal opportunity employer", "we're looking", "our team", "you'll",
          "benefits", "compensation", "salary", "we offer", "reporting to",
          "the role", "experience in"]
    s = 0.0
    for w in scam:
        c = t.count(w)
        if c:
            s += c + t[cut:].count(w)
    k = 0.0
    for w in ok:
        c = t.count(w)
        if c:
            k += c + t[cut:].count(w)
    if s >= 2 and s >= k + 1:
        return 1
    return -1

def lf_scam_jobboard_template_fields(text):
    import re
    t = text
    has_title = re.search(r"\bjob\s+title\s*:", t, re.I)
    has_reloc = re.search(r"\brelocation\s+available\s*:", t, re.I)
    has_ind = re.search(r"\bindustry\s*:", t, re.I)
    lead_id = re.search(r"^\s*\d{3,5}\s+\S", t)
    if has_reloc and (has_ind or has_title):
        return 1
    if has_title and has_ind and lead_id:
        return 1
    if lead_id and has_reloc:
        return 1
    return -1

def lf_non_scam_role_detail_balance(text):
    t = text.lower()
    n = len(t)
    cut = int(n * 0.6)
    strong = ["we're looking for", "we are looking for", "you'll", "you will",
              "responsibilities", "qualifications", "requirements", "our team",
              "join our", "the role", "this role", "work closely with",
              "equal opportunity employer", "years of experience", "benefits",
              "compensation", "reporting to", "collaborate with"]
    weak = ["team", "looking", "work", "help", "experience", "support",
            "new", "role"]
    neg = ["apply using below link", "drop-down", "greetings from", "ms word format",
           "make money", "work from home", "no experience needed", "weekly pay",
           "daily pay", "earn up to", "immediate start", "guaranteed income"]
    s = 0.0
    for w in strong:
        c = t.count(w)
        if c:
            s += 2 * c + 2 * t[cut:].count(w)
    for w in weak:
        c = t.count(w)
        if c:
            s += c + t[cut:].count(w)
    negs = 0.0
    for w in neg:
        c = t.count(w)
        if c:
            negs += 4 * (c + t[cut:].count(w))
    if negs == 0 and s >= 14:
        return 0
    if s >= 18 and s - negs >= 14:
        return 0
    return -1



def lf_scam_income_scheme_lex_balance(text):
    t = text.lower()
    pos = ["work from home", "work from anywhere", "from your computer", "unlimited income", "income potential", "financial freedom", "be your own boss", "own business", "make money", "earn money", "extra income", "substantial profits", "highly profitable", "change your life", "lifestyle you have always", "part time or full time", "no experience necessary", "no experience needed", "get paid", "great pay", "start today", "take the 5 minutes", "take 5 minutes", "few hours every day", "few hours a day", "unlimited earning", "little more than your computer", "paid training"]
    neg = ["responsibilities", "qualifications", "requirements", "bachelor", "degree", "years of experience", "experience in", "401(k)", "401k", "equal opportunity", "benefits", "salary range", "job description", "our client", "the company", "supervision", "reports to", "collaborate", "proficiency", "knowledge of", "certification", "compliance", "team of", "department", "position requires", "skills"]
    cut = int(len(t) * 0.55)
    head = t[:cut]
    tail = t[cut:]
    ph = sum(1 for w in pos if w in head)
    pt = sum(1 for w in pos if w in tail)
    nh = sum(1 for w in neg if w in head)
    nt = sum(1 for w in neg if w in tail)
    hits = ph + pt
    pos_score = ph + 2 * pt
    neg_score = nh + 2 * nt
    if hits >= 2 and pos_score >= 3 + 2 * neg_score:
        return 1
    return -1

def lf_scam_hype_no_requirements_struct(text):
    t = text.lower()
    hype = ["unlimited income", "income potential", "financial freedom", "be your own boss", "own business", "make money", "earn money", "get paid", "no experience", "no cost", "enroll", "affiliate", "online submission", "click here", "change your life", "dream lifestyle", "substantial profits", "highly profitable", "take the 5 minutes", "great pay", "extra income", "work from home", "work from anywhere", "commission based", "commission-only", "part time or full time"]
    formal = ["responsibilities", "qualifications", "requirements", "bachelor", "master", "degree", "401(k)", "401k", "equal opportunity", "benefits", "salary", "reports to", "supervision", "proficiency", "knowledge of", "ability to", "skills", "job description", "the company", "our client", "collaborate", "years of experience", "experience in", "certification", "compliance", "procedures", "regulations", "department", "management"]
    hh = sum(1 for w in hype if w in t)
    fh = sum(1 for w in formal if w in t)
    if len(text) >= 150 and hh >= 2 and fh == 0:
        return 1
    return -1

LFS = [lf_daily_cash_promise, lf_spare_time_income, lf_no_fee_pitch, lf_experience_requirement, lf_software_stack, lf_team_responsibilities, lf_scam_corp_overview_lex, lf_scam_clerical_generic_lex, lf_non_scam_team_culture_lex, lf_scam_slash_title_typo, lf_scam_paid_gig_lex, lf_scam_cv_email_deadline, lf_non_scam_formal_employer, lf_scam_apply_link_directive, lf_scam_apply_process_lex_balance, lf_scam_jobboard_template_fields, lf_non_scam_role_detail_balance, lf_scam_income_scheme_lex_balance, lf_scam_hype_no_requirements_struct]
