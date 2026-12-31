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
    if re.search(r"\b(?:commission|sales representative|insurance|licensed|manager position|real estate|independent contractor)\b", t):
        return ABSTAIN
    flexible = re.search(r"\b(?:from home|at home|spare time|free time|work anytime)\b", t)
    quick_cash = re.search(r"\b(?:daily pay|easy money|quick cash|instant pay|get paid today|start earning|extra income)\b", t)
    low_barrier = re.search(r"\b(?:no experience|no skills?|no fees?|anyone can|no interview|start today|sign up today)\b", t)
    if flexible and quick_cash and (low_barrier or re.search(r"\b(?:unlimited|easy|fast)\b", t)):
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


def lf_team_responsibilities(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:corporate overview|global provider of|products,?\s+systems\s+and\s+services|approximately\s+\d[\d,]*\s+(?:people|employees)|work from home|no experience|unlimited commission|start earning|sign up today|no fees to pay)\b", t):
        return ABSTAIN
    duties = re.search(r"\b(?:responsibilities|duties|responsible for)\b", t)
    collab = re.search(r"\b(?:work closely with|collaborate with|report(?:s|ing)? to|liaise with)\b", t)
    specific = re.search(r"\b(?:cross-functional|engineering team|product team|customer service team|marketing team|sales team|design team|development team|software|technical team|project team|department)\b", t)
    if duties and collab and specific:
        return 0
    return ABSTAIN




def lf_nonscam_generic_job_cues(text):
    import re
    t = text.lower()
    guard = r"\b(?:corporate overview|global provider of|products,?\s+systems\s+and\s+services|approximately\s+\d[\d,]*\s+(?:people|employees)|work from home|no experience|unlimited commission|sign up today|start earning|no fees to pay|\d{2},\d{3}\s+employees)\b"
    if re.search(guard, t):
        return ABSTAIN
    pos = ["team", "work", "looking", "business", "company", "experience", "customer", "responsibilities", "role", "management", "product", "marketing", "sales", "design", "development", "software", "engineer", "manager", "position", "opportunity"]
    hits = 0
    for w in pos:
        if re.search(r"\b" + w + r"\b", t):
            hits += 1
    if hits >= 5:
        return 0
    return ABSTAIN

def lf_scam_corporate_boilerplate(text):
    import re
    t = text.lower()
    pats = [r"corporate overview", r"global provider of", r"products,?\s+systems\s+and\s+services", r"approximately\s+\d[\d,]*\s+(?:people|employees)", r"employ(?:s|ing)?\s+approximately", r"people\s+in\s+\d+\s+countries", r"field\s+employ", r"maximize\s+recovery", r"services\s+to\s+the\s+oil\s+and\s+gas\s+industry"]
    hits = 0
    for p in pats:
        if re.search(p, t):
            hits += 1
    if hits >= 2:
        return 1
    return ABSTAIN

def lf_scam_multi_title_generic(text):
    import re
    t = text.lower()
    head = t[:350]
    terms = ["data entry", "administrative", "admin assistant", "customer service", "receptionist", "payroll", "clerk", "office assistant", "front desk"]
    cnt = sum(1 for x in terms if x in head)
    if cnt >= 2 and "/" in head and re.search(r"\b(?:duties|responsibilities|as needed|as assigned|position)\b", t):
        return 1
    return ABSTAIN

def lf_scam_generic_admin_duties(text):
    import re
    t = text.lower()
    if len(t) > 1500:
        return ABSTAIN
    if re.search(r"\b(?:years? of experience|degree|bachelor|master|proficiency|software|certification|license|salary|benefits)\b", t):
        return ABSTAIN
    pats = [r"answer(?:s|ing)? (?:telephone|incoming calls|phones)", r"greet(?:s|ing)? visitors", r"file|filing", r"fax", r"scan", r"sort and distribute mail", r"direct calls", r"take messages", r"other duties as assigned", r"performs other duties", r"as needed"]
    hits = 0
    for p in pats:
        if re.search(p, t):
            hits += 1
    if hits >= 3:
        return 1
    return ABSTAIN



def lf_nonscam_operational_task_detail(text):
    import re
    t = text.lower()
    tasks = [
        r"\bsort(?:ing|ed)? and (?:deliver|distribute) mail\b",
        r"\bmail(?:room| center)\b",
        r"\bmetering\b|\bfolding\b|\binserting\b",
        r"\benter (?:information|data)\b.{0,30}\bspreadsheets?\b",
        r"\bidentify charges\b|\bmatch (?:them|invoices?|charges) to billing\b",
        r"\bshipping and receiving\b|\bship files\b|\bsmall packages\b",
        r"\bschedule meetings\b|\bmaintain (?:files|records)\b|\bprocess invoices\b",
        r"\bcustomer service associate\b.{0,40}\bbased in\b",
        r"\bvalidate (?:data|information)\b|\bdata entry\b",
        r"\bverify (?:records|documents|information)\b|\breconcile\b"
    ]
    hits = sum(1 for p in tasks if re.search(p, t))
    scam = re.search(r"\b(?:no experience|no fees|unlimited commission|daily pay|weekly pay|easy money|work from home|start today|apply today|sign up today|only one position)\b", t)
    if hits >= 2 and not scam:
        return 0
    return ABSTAIN

LFS = [lf_daily_cash_promise, lf_spare_time_income, lf_no_fee_pitch, lf_experience_requirement, lf_software_stack, lf_team_responsibilities, lf_nonscam_generic_job_cues, lf_scam_corporate_boilerplate, lf_scam_multi_title_generic, lf_scam_generic_admin_duties, lf_nonscam_operational_task_detail]
