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
    """强调利用居家或闲暇时间快速赚钱。"""
    import re
    text = text.lower()
    flexible = re.search(r"\b(?:from home|at home|spare time|free time|work anytime)\b", text)
    if flexible and re.search(r"\b(?:cash|extra income|daily pay|easy money|start earning)\b", text):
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







def lf_clerk_vague_posting(text):
    import re
    t = text.lower()
    if len(t) < 200:
        return -1
    mash = re.search(r'(?:clerk|assistant|receptionist|representative|entry)\s*[/,]\s*[a-z ]{0,25}(?:clerk|assistant|receptionist|representative|service|entry|office|payroll)', t)
    duties = re.search(r'other duties as assigned|answer(?:ing)? (?:incoming |all )?(?:calls|telephone|lines)|greet(?:s|ing)? (?:and direct )?(?:visitors|callers)|fil(?:e|ing),? fax|data entry', t)
    hard = re.search(r'\b\d+\+?\s*years?\b|bachelor|master|degree in|proficiency in|required skills|qualifications|certification', t)
    vague = len(re.findall(r'as needed|as required|when appropriate|other duties|as assigned|other tasks', t))
    if mash and duties and not hard:
        return 1
    if duties and vague >= 2 and not hard:
        return 1
    return -1





def lf_scam_vacancy_apply_pattern(text):
    import re
    t = text.lower()
    pats = [r"apply before (the )?deadline", r"forward (their|your) (cv|resume)", r"fast processing of (your |the )?application", r"job vacancies?\s*@", r"vacanc(y|ies)\s*(@|:)", r"interested (person|applicants|candidates) should (forward|send|contact)", r"(great )?opportunit(y|ies) @", r"apply before\b", r"only (shortlisted|selected) candidates? will be contacted", r"interviews? (will be )?(held|conducted) on whatsapp"]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_professional_requirement_balance(text):
    t = text.lower()
    if len(t) < 300:
        return -1
    prof = ["years of experience", "bachelor", "master", "degree", "proficiency", "experience with", "experience in", "ability to", "strong communication", "team environment", "cross-functional", "self-motivated", "attention to detail", "problem solving", "track record", "project management", "stakeholders", "qualifications", "required", "preferred", "plus"]
    scam = ["no experience", "work from home", "earn", "weekly pay", "cash", "urgent", "act now", "hurry", "guaranteed", "fast processing", "limited slots", "easy money"]
    sp = 0
    for p in prof:
        sp += t.count(p)
    sn = 0
    for s in scam:
        sn += t.count(s)
    if sp >= 6 and sn == 0:
        return 0
    if sp >= 4 and sn <= 1:
        return 0
    return -1

def lf_posting_sections_structural(text):
    t = text.lower()
    scam = ["fast processing", "apply before deadline", "forward their cv", "forward your cv", "no experience needed", "no experience required", "easy money", "unlimited earning", "work from home and earn", "apply using below link", "using below link", "online submission", "complete your online submission", "commission based", "commission-only", "commission only", "performance bonus", "performance bonuses", "get paid", "great pay", "no cost", "short easy move"]
    for s in scam:
        if s in t:
            return -1
    fmt = 0
    for s in ["job title:", "role:", "relocation available", "bottom line", "industry:"]:
        if s in t:
            fmt += 1
    if fmt >= 2:
        return -1
    heads = ["responsibilities", "requirements", "qualifications", "benefits", "about the role", "what you will", "what you'll do", "who you are", "we are looking for", "we're looking for", "job description", "job duties", "essential skills", "nice to have", "preferred qualifications"]
    n = 0
    for h in heads:
        if h in t:
            n += 1
    if n >= 4:
        return 0
    if n == 3 and ("responsibilities" in t or "requirements" in t or "qualifications" in t) and ("experience" in t or "skills" in t or "degree" in t):
        return 0
    if n == 2 and ("experience" in t or "skills" in t or "degree" in t) and ("benefits" in t or "salary" in t or "compensation" in t):
        return 0
    return -1



def lf_non_scam_prof_pipeline_balance(text):
    import re
    t = text.lower()
    prof_terms = ["responsib", "qualific", "requirement", "experience", "degree", "bachelor", "preferred", "client", "customer", "report", "coordinat", "schedul", "manage", "develop", "design", "data", "system", "process", "procedure", "compliance", "guideline", "training", "benefit", "salary", "position", "support", "service", "project", "meeting", "vendor", "documentation", "kpi", "campaign", "content", "social media", "inbound", "escalat", "ticket", "crm", "team"]
    hype_terms = ["earn money", "make money", "fast cash", "extra income", "no experience", "no cost", "no fee", "work from anywhere", "own schedule", "get paid", "change your life", "guaranteed income", "unlimited income", "be your own boss", "sign up", "click here", "call now", "limited spots"]
    prof = 0
    for p in prof_terms:
        if p in t:
            prof += 1
    hype = 0
    for p in hype_terms:
        if p in t:
            hype += 1
    if hype == 0 and prof >= 4:
        return 0
    if hype == 0 and prof >= 3 and re.search(r"(years? of experience|bachelor|degree|resume|cover letter|benefits|equal opportunity)", t):
        return 0
    return -1

def lf_scam_home_income_balance(text):
    import re
    t = text.lower()
    pos = ["earn money", "make money", "extra income", "fast cash", "get paid", "paid weekly", "paid daily", "daily pay", "weekly pay", "work from home", "work from anywhere", "from home", "own schedule", "own hours", "flexible schedule", "flexible hours", "no experience", "no cost", "no fee", "background doesn't matter", "doesn't really matter", "dream", "lifestyle", "financial freedom", "be your own boss", "passive income", "unlimited", "start today", "apply now", "sign up", "great pay", "commission"]
    neg = ["responsibilities", "qualifications", "requirements", "preferred", "bachelor", "degree", "years of experience", "equal opportunity", "benefits", "salary range", "reports to", "report to", "team of", "our team", "company", "client", "customers", "software", "systems", "engineer", "designer", "manager"]
    n = len(t)
    tail = t[int(n * 0.65):]
    score = 0.0
    hits = 0
    for p in pos:
        if p in t:
            score += 1.0
            hits += 1
        if p in tail:
            score += 1.5
    negs = 0
    for p in neg:
        if p in t:
            negs += 1
    net = score - 1.2 * negs
    if hits >= 3 and net >= 3:
        return 1
    return -1



def lf_apply_via_link_pitch(text):
    import re
    t = text.lower()
    pats = [
        r"apply (?:to this job )?(?:using|via|through) (?:the )?(?:below|this|following) link",
        r"submit (?:your )?(?:application|resume|cv) (?:via|through|using) (?:this|the below|the following|below) link",
        r"follow (?:the|this|below) link",
        r"click (?:here|the link|this link|below)",
        r"create your profile",
        r"select the .{0,60} position from the (?:job opening )?drop",
        r"proactively looking for an opportunity",
        r"find more jobs at"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_anonymous_boilerplate_duties(text):
    t = text.lower()
    n = len(text)
    if n < 220 or n > 3000:
        return -1
    boiler_terms = ["other duties as assigned","other duties and projects","as assigned","as needed","as requested","as scheduled","perform various","performs other duties","perform other duties","primary duties","essential job functions","reasonable accommodation","duties & responsibilities","duties and responsibilities","responsibilities include","meet business needs","regularly attends","overtime hours","as appropriate","in no way states"]
    anchor_terms = ["we are","we're","our company","join our","about us","benefits","salary","compensation","qualifications","requirements","education","degree","license","certification","equal opportunity","apply online","careers page","company website","full-time","part-time","hourly","per year","per hour","located in","based in","headquartered","we offer","our mission","team","reports to","you will","you have","years of experience"]
    boiler = 0
    for w in boiler_terms:
        if w in t:
            boiler += 1
    if boiler < 3:
        return -1
    anchor = 0
    for w in anchor_terms:
        if w in t:
            anchor += 1
    if anchor == 0:
        return 1
    return -1

def lf_cv_email_fast_processing(text):
    import re
    t = text.lower()
    pats = [
        r"forward (?:their|your) (?:cv|resume)",
        r"interested (?:person|persons|candidates?) should (?:forward|send|email|submit)",
        r"fast processing",
        r"apply before (?:the )?deadline",
        r"(?:cv|resume) via email for (?:fast|immediate|quick)",
        r"email for fast",
        r"resume to (?:the )?(?:following|below) email",
        r"forward your (?:cv|resume|application)"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

LFS = [lf_daily_cash_promise, lf_spare_time_income, lf_no_fee_pitch, lf_experience_requirement, lf_software_stack, lf_clerk_vague_posting, lf_scam_vacancy_apply_pattern, lf_professional_requirement_balance, lf_posting_sections_structural, lf_non_scam_prof_pipeline_balance, lf_scam_home_income_balance, lf_apply_via_link_pitch, lf_anonymous_boilerplate_duties, lf_cv_email_fast_processing]
