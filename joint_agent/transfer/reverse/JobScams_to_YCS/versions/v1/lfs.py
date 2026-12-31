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
    if not flexible:
        return ABSTAIN
    if re.search(r"\b(?:responsibilities|qualifications|requirements|benefits|salary|equal opportunity|customer|sales|commission|manager|interview|candidate|position|experience)\b", t):
        return ABSTAIN
    income = sum(1 for p in [r"\bcash\b", r"\bextra income\b", r"\bdaily pay\b", r"\beasy money\b", r"\bstart earning\b", r"\bunlimited earning\b"] if re.search(p, t))
    if income >= 2:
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
    guard = r'\b(?:corporate overview|global provider of|products,?\s+systems\s+and\s+services|approximately\s+\d[\d,]*\s+(?:people|employees)|work from home|no experience|unlimited commission|sign up today|start earning|no fees to pay|\d{2},\d{3}\s+employees|apply via this link|apply using below link|below link|click here to apply|for further information visit|see more at|complete (?:a )?job application|select the .{0,40} position from)\b'
    if re.search(guard, t):
        return ABSTAIN
    head = t[:250]
    title_terms = r'\b(?:engineers?|developers?|specialists?|analysts?|assistants?|representatives?|managers?|coordinators?|technicians?|designers?|directors?|administrators?|clerks?|consultants?)\b'
    if len(re.findall(title_terms, head)) >= 3 and re.search(r'\b(?:hiring for|openings?|positions?)\b', head):
        return ABSTAIN
    if re.search(r'\b(?:data entry|administrative|admin|clerk|assistant|customer service|receptionist)\b', head) and '/' in head and re.search(r'\b(?:needed|immediately|apply now)\b', head):
        return ABSTAIN
    pos = ['team', 'work', 'looking', 'business', 'company', 'experience', 'customer', 'responsibilities', 'role', 'management', 'product', 'marketing', 'sales', 'design', 'development', 'software', 'engineer', 'manager', 'position', 'opportunity']
    hits = 0
    for w in pos:
        if re.search(r'\b' + w + r'\b', t):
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



def lf_scam_application_redirect_link(text):
    import re
    t = text.lower()
    strong = [
        r"\bfind more jobs at\b",
        r"\bapply to this job using (?:the )?below link\b",
        r"\bfollow the link and instructions below\b",
        r"\busing below link\b",
        r"\bcreate your profile\b",
        r"\bapply directly to this job posting\b"
    ]
    if any(re.search(p, t) for p in strong):
        return 1
    weak = [
        r"\bbelow link\b",
        r"\bvisit us at\b",
        r"\bsign up today\b",
        r"\bstart earning today\b",
        r"\bjoin us\b",
        r"\bapply now\b",
        r"\bclick here\b"
    ]
    cnt = sum(1 for p in weak if re.search(p, t))
    if cnt >= 2 and re.search(r"\b(?:job|position|opening|apply|candidate|recruit)\b", t):
        return 1
    return ABSTAIN

def lf_nonscam_local_role_template(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:below link|find more jobs|apply to this job using|sign up today|start earning|unlimited commission|no fees|only one manager position)\b", t):
        return ABSTAIN
    score = 0
    if re.search(r"\bwill be based in\b", t):
        score += 2
    if re.search(r"\bright candidate\b", t):
        score += 1
    if re.search(r"\bintegral part of (?:our|the) team\b", t):
        score += 1
    if re.search(r"\bresponsibilities include\b", t):
        score += 1
    if re.search(r"\bcustomer service\b", t):
        score += 1
    if score >= 4:
        return 0
    return ABSTAIN

def lf_scam_apply_instruction_anomaly(text):
    import re
    t = text.lower()
    cues = [
        r"\bdirect email and phone calls are not being considered\b",
        r"\bencouraged to apply directly to this job posting\b",
        r"\bfollow the link and instructions below\b",
        r"\bcreate your profile\b",
        r"\bmany openings\b",
        r"\bfind more jobs at\b",
        r"\bapply to this job using below link\b"
    ]
    cnt = sum(1 for p in cues if re.search(p, t))
    if cnt >= 2:
        return 1
    if re.search(r"\bdirect email and phone calls are not being considered\b", t):
        return 1
    if re.search(r"\b(?:find more jobs|follow the link and instructions below|apply to this job using below link)\b", t):
        return 1
    return ABSTAIN



def lf_scam_redirect_or_truncated_pitch(text):
    import re
    t = text.lower()
    redirect = re.search(r'\b(?:apply using (?:the )?below link|below link|click here to apply|click (?:this )?link|for (?:more|further) information visit|see more at|read more at|view full (?:job|description)|complete (?:a )?job application|select the .{0,40} position from)\b', t)
    if redirect:
        if re.search(r'\b(?:job|position|apply|application|hiring|opening|opportunity|resume)\b', t):
            if not re.search(r'\b(?:salary range|benefits|401\(k\)|equal opportunity employer|employment type|job type)\b', t):
                return 1
    if re.search(r'\.\.\.', t) and re.search(r'\b(?:see more|read more|more at|continue reading)\b', t):
        if re.search(r'\b(?:job|position|duties|responsibilities|requirements)\b', t):
            return 1
    return ABSTAIN

def lf_scam_multi_title_hiring_sprint(text):
    import re
    t = text.lower()
    head = t[:300]
    title_pats = [
        r'\bengineers?\b', r'\bdevelopers?\b', r'\bspecialists?\b', r'\banalysts?\b',
        r'\bassistants?\b', r'\brepresentatives?\b', r'\bmanagers?\b', r'\bcoordinators?\b',
        r'\btechnicians?\b', r'\bdesigners?\b', r'\bdirectors?\b', r'\badministrators?\b',
        r'\bclerks?\b', r'\bconsultants?\b'
    ]
    cnt = sum(1 for p in title_pats if re.search(p, head))
    if cnt >= 3 and re.search(r'\b(?:hiring for|openings?|positions?|we are hiring|now hiring|multiple)\b', head):
        if not re.search(r'\b(?:requirements?|qualifications?|responsibilities|benefits|salary|degree|years? of experience)\b', t[:600]):
            return 1
    admin_pats = [r'\bdata entry\b', r'\badministrative\b', r'\badmin assistant\b', r'\bcustomer service\b', r'\breceptionist\b', r'\bclerk\b', r'\boffice assistant\b', r'\bfront desk\b']
    acnt = sum(1 for p in admin_pats if re.search(p, head))
    if acnt >= 2 and re.search(r'\b(?:needed|hiring|wanted|immediately|apply now|team members are needed)\b', head):
        return 1
    return ABSTAIN

def lf_nonscam_degree_or_certification_requirements(text):
    import re
    t = text.lower()
    qual = [
        r'\b(?:bachelor.{0,1}s?|master.{0,1}s?|associate.{0,1}s?|ph\.?d)\s+degree\b',
        r'\bdegree\s+in\s+(?:computer science|engineering|business|accounting|finance|nursing|related field)\b',
        r'\b\d+\+?\s+years?\s+(?:of\s+)?(?:relevant\s+|related\s+|professional\s+)?experience\b',
        r'\b(?:professional|certified|licensed|registered)\s+(?:engineer|nurse|accountant|technician|electrician|plumber)\b',
        r'\b(?:pmp|pe|rn|md|cpa|cissp|aws|azure|cisco)\s+certif',
        r'\bproficiency\s+in\s+(?:microsoft|excel|word|sql|python|java|javascript|linux|windows)\b',
        r'\b(?:valid|active|current)\s+(?:driver.{0,1}s?\s+)?license\b'
    ]
    hits = sum(1 for p in qual if re.search(p, t))
    if re.search(r'\b(?:unlimited income|income potential|no fees|sign up today|start earning|change your life|be your own boss|work from home|no experience necessary|no prior experience)\b', t):
        return ABSTAIN
    if hits >= 2:
        return 0
    if hits >= 1 and re.search(r'\b(?:company|benefits|salary|responsibilities|qualifications|equal opportunity|team)\b', t):
        if not re.search(r'\b(?:apply using below link|see more at|for further information visit)\b', t):
            return 0
    return ABSTAIN

LFS = [lf_daily_cash_promise, lf_spare_time_income, lf_no_fee_pitch, lf_experience_requirement, lf_software_stack, lf_team_responsibilities, lf_nonscam_generic_job_cues, lf_scam_corporate_boilerplate, lf_scam_multi_title_generic, lf_scam_generic_admin_duties, lf_scam_application_redirect_link, lf_nonscam_local_role_template, lf_scam_apply_instruction_anomaly, lf_scam_redirect_or_truncated_pitch, lf_scam_multi_title_hiring_sprint, lf_nonscam_degree_or_certification_requirements]
