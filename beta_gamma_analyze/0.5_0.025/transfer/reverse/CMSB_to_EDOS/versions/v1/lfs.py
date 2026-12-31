"""CMSB 英文短文本初始规则。0 表示无性别歧视，1 表示有性别歧视。"""

ABSTAIN = -1


def lf_sexist_exclusion(text):
    """以性别为由否定参与某项活动的资格或能力。"""
    import re

    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:stop saying|who says|wrong to say|myth that)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:women|woman|girls|females|a girl) (?:just |really )?"
                 r"(?:can't|cannot|can not|shouldn't|should not|have no business) "
                 r"(?:driv\w*|vot\w*|play\w*|lead\w*|announc\w*|call\w*|commentat\w*|talk\w* about sports)\b"
                 r"|\b(?:women|girls) (?:belong in the kitchen|don't belong in sports)\b", t):
        return 1
    return ABSTAIN


def lf_sexist_stereotype(text):
    """把负面特质归于整个性别群体。"""
    import re

    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:not all|stop saying|sexism|misogyny|who says)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:women|girls|females) are (?:all |so |just |too )?"
                 r"(?:stupid|dumb|inferior|irrational|annoying|emotional|bad drivers|gold diggers)\b"
                 r"|\b(?:men|boys|guys) are (?:always |naturally )?"
                 r"(?:smarter|better|funnier|more capable) than (?:women|girls|females)\b", t):
        return 1
    return ABSTAIN


def lf_sexist_insult(text):
    """直接使用带有性别贬损意味的称呼。"""
    import re

    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:don't call|stop calling|called me|he said|she said|sexist)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:this|that|you|she's a|she is a) (?:stupid |dumb |fucking )?"
                 r"(?:bitch|slut|whore)\b", t):
        return 1
    return ABSTAIN


def lf_sexist_disclaimer(text):
    import re
    s = text.lower()
    m = re.search(r"\bnot (?:to be |being )?sexist[, ]+but\b(.{0,65})", s, re.S)
    if not m:
        return ABSTAIN
    clause = re.split(r"[.!?\n]", m.group(1))[0]
    if not re.search(r"\b(?:women|woman|girls?|females?)\b", clause):
        return ABSTAIN
    if re.search(r"\b(?:that|this|the|his|her|my)\s+woman\b", clause):
        return ABSTAIN
    if re.search(r"\ba\s+woman\s+(?:now|anymore)\b", clause):
        return ABSTAIN
    return 1


def lf_nonsexist_equality(text):
    """明确支持平等权利或反对性别歧视。"""
    import re

    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:don't|do not|against|oppose|but)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:gender equality|equal (?:pay|rights) for women|women deserve respect|"
                 r"respect women|stop sexism|end sexism|sexism is wrong)\b", t):
        return 0
    return ABSTAIN


def lf_nonsexist_appreciation(text):
    """明确肯定女性的能力和贡献。"""
    import re

    t = text.lower()
    if re.search(r"\b(?:not|never|but|except|despite)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:strong|inspiring|talented|amazing|brilliant|successful) (?:women|woman|girls)\b"
                 r"|\bwomen are (?:so |truly )?(?:amazing|remarkable|strong|incredible)\b", t):
        return 0
    return ABSTAIN


def lf_nonsexist_celebration(text):
    """妇女节祝福或庆祝女性成就的表达。"""
    import re

    t = text.lower().replace("’", "'")
    if re.search(r"\bhappy #?(?:international ?)?women'?s ?day\b"
                 r"|\bcelebrat(?:e|ing) (?:all |the achievements of )?women\b", t):
        return 0
    return ABSTAIN


def lf_nonsexist_conversation(text):
    """简短的普通对话，有性别指向或辱骂线索时弃权。"""
    import re

    t = text.strip().lower()
    if re.search(r"\b(?:wom[ae]n|girls?|females?|m[ae]n|boys?|she|her|he|his|"
                 r"sex\w*|bitch\w*|sluts?|whores?|hate|stupid|idiots?)\b", t):
        return ABSTAIN
    if re.fullmatch(r"(?:mention\d+\s+)*(?:thanks|thank you|great|nice|what|where|how|when|why|"
                    r"i think|i like|i love)\b[^\n]{0,100}", t):
        return 0
    return ABSTAIN




def lf_new_nonsexist_link_women_topic(text):
    import re
    t = text.lower()
    if not ("http://" in t or "https://" in t or "www." in t or "t.co/" in t):
        return -1
    if not re.search(r"\b(women|woman|girls?|female|feminist|mothers?|mums?|moms?|wife|daughter|sister|she|her)\b", t):
        return -1
    hostile = (r"(bitch|whore|slut|cunt|stupid|dumb|idiot|shut up|annoying|disgusting|vile|pathetic|useless|inferior"
               r"|kitchen|sandwich|barefoot|real man|make a woman cry|women should|women belong|shouldn(?:'|’)?t|not capable|weaker sex"
               r"|\b(?:women|girls|females)\s+(?:don(?:'|’)?t|do not|shouldn(?:'|’)?t|should not|can(?:'|’)?t|cannot|won(?:'|’)?t|aren(?:'|’)?t|must not)\s+(?:belong|do|be|play|wrestle|compete|drive|work|lead|vote|fight|act|wear|talk|speak)\b"
               r"|(?:don(?:'|’)?t|do not|shouldn(?:'|’)?t|should not|can(?:'|’)?t)\s+(?:belong|play|wrestle|compete|drive|fight)\b"
               r"|wrong for (?:a |an |any |the )?(?:[\w.'-]+ ){0,3}(?:girl|woman|female)s? to\b)")
    if re.search(hostile, t):
        return -1
    return 0

def lf_new_sexist_negative_opinion_women(text):
    import re
    t = text.lower()
    if not re.search(r"\b(women|woman|females?|girls?|ladies|she|her|feminists?)\b", t):
        return -1
    if re.search(r"(don'?t like|do not like|not a fan of|can'?t stand)\s+(how|when|that|why|the way)\b[^.]{0,30}\b(women|woman|girls?|females?)\b", t):
        return -1
    gens = r"\b(women|woman|females?|girls?|ladies|commentator|sportscaster|referee|anchor|host|reporter|pundit|driver)\b"
    pats = [
        r"(don'?t like|do not like|not a fan of|can'?t stand|can not stand|won'?t date|wouldn'?t date|never date)[^.]{0,45}" + gens,
        gens + r"[\w']{0,18}\s+[^.]{0,30}\b(bug me|bugs me|bother me|annoy|irritat|embarr?as{1,2}|a joke|too much|terrible|awful|useless|pathetic)\b",
        r"(can'?t see|wouldn'?t vote|would never vote|couldn'?t vote|never vote)[^.]{0,45}\b(woman|women|female|girl)\b",
        r"\b(woman|women|female|females?|girl)\b[^.]{0,35}\b(wouldn'?t vote|shouldn'?t be allowed|shouldn'?t be in|shouldn'?t be playing|should be at home|belong in the kitchen|make me a sandwich|inferior to men|less capable|too emotional|no business|know their place|their place is)\b",
        r"\b(real man|make a woman cry|women belong|women should be|women must be)\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_new_nonsexist_appreciation_lex(text):
    t = text.lower()
    pos = ["love of a woman", "love women", "love of women", "love a woman",
           "women are beautiful", "women are powerful", "women are strong", "women are amazing",
           "women are awesome", "strong women", "amazing women", "powerful women", "brilliant women",
           "respect women", "support women", "proud of women", "women's achievements", "women leaders",
           "women are incredible", "beautiful women", "wonderful women", "women are the best",
           "girls are amazing", "women deserve", "women's rights", "gender equality",
           "women can do anything", "great women", "empowered women", "women are gems"]
    neg = ["bitch", "whore", "slut", "cunt", "stupid", "dumb", "idiot", "shut up", "annoying",
           "disgusting", "vile", "pathetic", "useless", "inferior", "kitchen", "sandwich", "barefoot",
           "too emotional", "shouldn't be allowed", "women can't", "women drivers", "hate women",
           "can't stand women", "bug me", "don't like women", "real man", "make a woman cry", "women belong"]
    p = 0
    for w in pos:
        if w in t:
            p += 1
    n = 0
    for w in neg:
        if w in t:
            n += 1
    if n > 0:
        return -1
    if p >= 1 and (p - n) >= 1:
        return 0
    return -1

def lf_new_nonsexist_womens_hashtag(text):
    import re
    t = text.lower()
    if not re.search(r"#(women'?s?day\w*|internationalwomensday|adaywithoutwomen|womensrights|girlpower|womenempowerment|equality|feminism|feminists?)\b", t):
        return -1
    hostile = (r"(bitch|whore|slut|cunt|stupid|dumb|idiot|shut up|annoying|disgusting|vile|pathetic|useless|inferior"
               r"|kitchen|sandwich|barefoot|real man|make a woman cry|protect women|women should|women belong|shouldn'?t|not capable|weaker sex|worse than)")
    if re.search(hostile, t):
        return -1
    pos = (r"(happy|celebrat|proud|thank|love|respect|beautiful|powerful|amazing|strong|brilliant|salute"
           r"|appreciate|empower|succeed|wish|joy|bless|inspiring|hero|great|champion|equal)")
    if re.search(pos, t):
        return 0
    return -1

def lf_new_sexist_group_generalization(text):
    import re
    t = text.lower()
    if not re.search(r"\b(women|woman|girls?|females?)\b", t):
        return -1
    if re.search(r"(not|never|aren'?t)\s+(inferior|weak|stupid|dumb|less capable|useless|incapable|less intelligent)", t):
        return -1
    pats = [
        r"\b(women|girls|females)\s+(are|r|is|be|all|just|such|so|too|very|really|like|always)\s+[^.]{0,20}\b(stupid|dumb|emotional|drama|dramatic|annoying|inferior|incompetent|useless|weak|terrible|horrible|worse|irresponsible|pathetic|a joke|bad at|disgusting|nothing but|not capable|unfit|trouble)\b",
        r"\ball (women|girls|females)\b[^.]{0,30}\b(are|be|like|want|need|think|do)\b[^.]{0,20}\b(stupid|dumb|emotional|drama|annoying|inferior|bad|terrible|worse|irresponsible|pathetic|a joke|nothing|useless|weak|incompetent|can'?t)\b",
        r"\b(women|girls|females)\s+(can'?t|cannot|could never|aren'?t capable of|are unable to)\s+(drive|think|lead|cook|play|understand|handle|be leaders?|be president|be trusted|do anything|do the job|be in charge|compete|vote|read|write)\b",
        r"\b(women|girls|females)\s+(should|must|need to)\s+(stay at home|be at home|be in the kitchen|learn to cook|know their place|be seen|obey|serve|submit|serve men)\b",
        r"\b(barefoot|back to the kitchen|in the kitchen|women drivers|woman driver|make me a sandwich|women belong|their place is)\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_new_nonsexist_mkr_show_talk(text):
    import re
    t = text.lower()
    show = re.search(r"#mkr\b|\bmkr\b|my kitchen rules|killer ?blondes", t)
    kat_only = re.search(r"\bkat\b", t)
    if not (show or kat_only):
        return -1
    if re.search(r"\b(women|woman|girls|females|ladies|men|guys)\b[^.!?]{0,30}\b(are all|are so|always|never|can'?t|shouldn'?t|should|belong|too (emotional|dramatic|dumb|stupid)|inferior|all the same)\b", t):
        return -1
    if re.search(r"\b(women|girls|females)\b[^,;]{0,25}\b(should|must|need to|ought to|belong|inferior|less|can'?t)\b", t):
        return -1
    person_cue = re.search(r"\b(kat|blondes|blondies|nikki|andre|tarts?|cook|cooks|cooking|judges?|episode|team|eliminated|smirking|vile|nasty|bitch|reprehensible|piece of work|gtfo|omfg|feckk+|served|restaurant|dish|meal)\b", t)
    if show and person_cue:
        return 0
    if kat_only and re.search(r"\b(nasty|vile|reprehensible|piece of work|smirking|bitch|tarts?|eliminated|blondes|blondies)\b", t):
        return 0
    return -1

def lf_new_sexist_role_prescription(text):
    import re
    for s in re.split(r"[.!?\n]+", text.lower()):
        if not s.strip():
            continue
        g = r"(wife|wives|woman|women|girl|girls|female|females|ladies)"
        neg_modal = r"(shouldn'?t|should not|mustn'?t|must not|ought not|cannot|can'?t|aren'?t allowed to|are not allowed to)"
        neg_duty = r"(work|have a (job|career)|career|be (a )?(leader|boss|manager|ceo|doctor|engineer|scientist|politician|soldier|cop)|lead|drive|study|go to (school|college|university)|play (sports|football|soccer|basketball|cricket|games|rugby|tennis)|compete|vote|fight|join the (army|military|police|marines)|earn|speak (in public|up)|be in (politics|charge|power)|do (business|science|maths?|tech)|wear (pants|trousers))"
        if re.search(r"\b" + g + r"\b[^,;]{0,40}\b" + neg_modal + r"\b(?![^,;]{0,15}\b(have to|need to|gotta))[^,;]{0,50}\b" + neg_duty + r"\b", s):
            return 1
        pos_modal = r"(should|must|ought to|needs? to|has to|have to|expected to|supposed to|is meant to|are meant to|is to be|are to be)"
        duty = r"(stay (at )?home|stay-at-home|housewife|homemaker|clean (the )?(house|home|kitchen|bathroom)|do the (cooking|cleaning|chores|dishes|laundry)|cook(ing)?( and| &)? ?clean(ing)?|raise (the |our |my |their |his )?(kids|babies|baby|family)|take care of (the |our |my )?(house|home|kids|family|husband)|be (a )?(homemaker|housewife|mother|submissive|obedient|docile|quiet)|in the kitchen|serve (him|her|men|me|her husband|their husband|their man)|obey|submit|not work|never work|quit (her|the|their) (job|career|work)|give up (her|the|their) (job|career)|make (him|me|her husband|their husband) (a )?(sandwich|dinner|breakfast|food))"
        if re.search(r"\b" + g + r"\b[^,;]{0,35}\b" + pos_modal + r"\b(?![^,;]{0,25}\b(not|n't|able to|have to|need to|have the right|deserve|be (paid|treated|respected|free|equal|allowed)|get to))[^,;]{0,45}\b" + duty + r"\b", s):
            return 1
        if re.search(r"\b(i|i'?d|i would|we|men|he|they)\b[^,;]{0,30}\b(want|wants|expect|expects|need|needs|prefer|prefers|wouldn'?t mind|don'?t mind|don'?t want|don'?t let|would like)\b[^,;]{0,45}\b(wife|woman|women|girl|girls|females?)\b[^,;]{0,55}\b(stay (at )?home|stay-at-home|not (ever )?work|never work|ever work|quit|give up (her|the|their) (job|career)|do the (housework|cooking|cleaning|chores)|raise (the |our |my )?(kids|babies?)|be (a )?(housewife|homemaker|submissive|obedient)|in the kitchen|cook(ing)?( and| &)? ?clean(ing)?)\b", s):
            return 1
        if re.search(r"\b(stay[ -]at[ -]home|house ?wife|homemaker)\b[^,;]{0,20}\b(wife|woman|women|girl|girls)\b", s) and re.search(r"\b(i|i'?d|i would|wouldn'?t mind|don'?t mind|want|like|love|need|prefer)\b", s):
            return 1
        if re.search(r"\b(traditional|submissive|obedient|docile) (wife|woman|women|girls|housewife|ladies|female)\b", s):
            return 1
        if re.search(r"\b(women|woman|girls|wives|a wife)\b(?:(?:(?!n't|not )[^,;]){0,25})\b(belong|belongs|go|goes)\b[^,;]{0,30}\b(kitchen|home|house|to (men|their husband|their man|her husband))\b", s):
            return 1
    return -1

def lf_new_sexist_first_person_judgment(text):
    import re
    t = text.lower()
    veto = r"(sexis|discriminat|harass|equal|misogyn|the way|how (women|girls|females) (are|get|were)|why (women|girls|females)|treated|catcall|sexualiz|objectif|paid less|underpaid|be able to|allowed to be|hurt|abuse|assault|violen|victim|\brape|\braping|\braped)"
    for s in re.split(r"[.!?\n]+", t):
        if not s.strip():
            continue
        if not re.search(veto, s):
            if re.search(r"\bi\b[^,;]{0,20}\b(don'?t|dont|do not|can'?t|cannot|won'?t|wouldn'?t|never)\b[^,;]{0,30}\b(expect|like|want|approve|tolerate|stand|mind|find it (right|ok|okay|fine|acceptable|appropriate)|think it'?s (right|ok|okay|fine|acceptable|appropriate))\b[^,;]{0,55}\b(women|woman|girls|girl|females|female|chicks)\b", s):
                return 1
            if re.search(r"\b(i|one|we|people)\b[^,;]{0,12}\b(expect|expects|expected|thought|assume|assumed|figured|figure)\b[^,;]{0,30}\b(women|woman|girls|girl|a woman|a girl|females)\b[^,;]{0,25}\b(to be|to act|to know|to understand|would be|not to|should)\b", s):
                return 1
            if re.search(r"\b(when|if|whenever|once|every time|as soon as)\b[^,;]{0,40}\b(a |any |my |some |the )?(girl|girls|woman|women|chick|female|females)\b[^,;]{0,45}\b(i|we|guys|men)\b[^,;]{0,25}\b(turn it off|turn off|switch (it )?off|walk away|stop listening|stop watching|ignore|mute|change the (channel|station)|can'?t (listen|watch|stand))\b", s):
                return 1
            if re.search(r"\b(i|we|one|men|guys)\b[^,;]{0,15}\b(don'?t|dont|never|won'?t|not)\b[^,;]{0,20}\b(talk|discuss|debate|argue|listen to|chat)\b[^,;]{0,30}\b(sports?|football|soccer|basketball|rugby|cricket|politics|business|cars|games|gaming|tech|espn|science|history)\b[^,;]{0,40}\b(with|to|about|from)\b[^,;]{0,40}\b(women|woman|girls|girl|females)\b", s):
                return 1
            if re.search(r"\b(i|i'm|i am|we)\b[^,;]{0,20}\b(turn it off|turn off|switch (it )?off|walk away|stop listening|stop watching|ignore|mute|change the (channel|station))\b[^,;]{0,30}\b(when|if|whenever|once|every time)\b[^,;]{0,25}\b(a |any |my |some |the )?(girl|girls|woman|women|chick|female|females)\b", s):
                return 1
        if re.search(r"\b(women|woman|girls|girl|females)\b[^,;]{0,20}\b(shouldn'?t|should not|mustn'?t|must not|aren'?t allowed to|are not allowed to|can'?t|cannot)\b(?!\s*(have to|need to|gotta))[^,;]{0,30}\b(play (sports|football|soccer|rugby|cricket|games)|drive|work|have a career|lead|be (a )?(leader|boss|manager|coach)|lift|fight|game|surf|drink|swear|speak (up|in public)|be in (charge|power|politics)|vote|study (science|maths?|engineering)|do (maths?|science|business|tech))\b", s):
            return 1
        if re.search(r"\b(sorry|no offence|no offense)\b[^,;]{0,20}\b(but|though|however)\b[^,;]{0,70}\b(women|woman|girls|females|female)\b[^,;]{0,40}\b(are|can'?t|should|shouldn'?t|always|never|too|more|less|need|belong|don'?t)\b", s):
            return 1
    return -1

def lf_new_sexist_gender_negative_gen(text):
    import re
    t = text.lower()
    g = r"(women|woman|girls|girl|females|female|ladies|chicks)"
    neg_adj = r"(too (emotional|sensitive|dramatic|petty|crazy|stupid|dumb|weak|loud|nagging|bossy|hormonal|jealous|irrational|insecure|vain|shallow|manipulative|catty|needy)|so (emotional|dramatic|petty|crazy|stupid|dumb|weak|bossy|needy|annoying)|emotional|petty|dramatic|crazy|irrational|inferior|incompetent|useless|stupid|dumb|weak|shallow|vain|catty|nagging|hysterical|overly sensitive|bad (drivers|at driving)|terrible (drivers|at driving)|worse than men|not as (smart|good|strong|capable|logical)|less (intelligent|capable|rational|logical|smart)|incapable|inferior to men|a joke|a waste of space|no good|only good for|good for (nothing|cooking|cleaning|sex)|not (smart|strong|capable|rational|logical) enough)"
    if re.search(r"\b" + g + r"\b\s+(are|is|r|be|are just|are always|are all|always|still)\b(?!\s*not\b)[^.!?]{0,45}\b" + neg_adj + r"\b", t):
        return 1
    if re.search(r"\b" + g + r"\b\s+(can'?t|cannot|can not|aren'?t able to|are not able to)\b[^.!?]{0,30}\b(understand|drive|park|play (sports|football|soccer|games|chess)|do (maths?|math|science|tech|business)|read a map|think (straight|logically|clearly|rationally)|lead|decide|handle|judge|vote|compete|be (good|smart|strong|capable|rational|logical)|know anything|get it)\b", t):
        return 1
    if re.search(r"\b" + g + r"\b\s+(don'?t (know|understand)|never (know|understand)|don'?t have (a )?(clue|brains)|lack (the )?(ability|brains|intelligence)|aren'?t (smart|strong|capable|rational))\b", t):
        return 1
    if re.search(r"\b(a|any|every) (woman|girl|female|chick)\b[^.!?]{0,25}\b(can'?t|cannot|can not|shouldn'?t|is not capable|don'?t know|isn'?t (smart|strong|capable|rational)|needs? a man|can never)\b", t):
        return 1
    if re.search(r"\b" + g + r"\b[^.!?]{0,15}\b(are|is) (all )?(the same|alike|only good for|just for|meant for|incapable of (thinking|driving|logic|reason))\b", t):
        return 1
    if re.search(r"\b" + g + r"\b(?:(?:(?!n't|not )[^.!?]){0,20})\b(should|must|need to|needs to|ought to|belong|belongs)\b[^.!?]{0,20}\b(know (their|her) place|be (seen|heard) (and )?not (heard|seen)|be quiet|be silent|stay in (their|the) place|be (obedient|submissive|servant|servants|property|objects?)|do what (they|she)('?re| are) told|be (inferior|less than)|be (good )?(only )?for|serve (men|him|her husband)|in the kitchen|at home|to (men|him|her husband|their husband|their man))\b", t):
        return 1
    return -1



def lf_new_sexist_access_exclusion(text):
    import re
    t = text.lower()
    if re.search(r'\b(would not|wouldn.?t|don.?t|do not)\b.{0,30}\b(want|like|let|allow)\b.{0,30}\b(woman|women|girl|female)\b', t):
        return 1
    if re.search(r'\b(hire|pick|choose|prefer)\b.{0,25}\b(man|men|male)\b.{0,25}\b(over|rather than|instead of)\b.{0,25}\b(woman|women|female)\b', t):
        return 1
    return -1

def lf_new_sexist_role_discomfort(text):
    import re
    t = text.lower()
    if re.search(r'\b(girl|girls|woman|women|female|females)\b.{0,50}\b(drummer|drummers|driver|drivers|player|players|coach|coaches|narrator|narrators|gamer|gamers|engineer|engineers|scientist|scientists)\b.{0,40}\b(don.?t|do not|doesn.?t|not)\b.{0,25}\b(look right|look good|belong|fit|sound right)\b', t):
        return 1
    if re.search(r'\b(when|if|every time)\b.{0,30}\b(a |the )?(woman|women|girl|girls|female)\b.{0,50}\b(coach|coaches|coaching|narrate|narrates|narrating|play|plays|playing|drive|drives|driving)\b.{0,70}\b(punch|puke|sick|can.?t stand|cannot stand|hate|dislike|don.?t like|don.?t want|shouldn.?t|should not|wanna)\b', t):
        return 1
    if re.search(r'\b(girl|girls|woman|women|female)\b.{0,40}\b(should not|shouldn.?t|can.?t|cannot|don.?t|do not)\b.{0,40}\b(football|sports|baseball|gaming|drums|tech|science|math|driving)\b', t):
        return 1
    return -1

def lf_new_sexist_essentialist_trait(text):
    import re
    t = text.lower()
    if re.search(r'\b(women|woman|girls|female|females|men|man|male|males)\b.{0,50}\b(in (your|their|our|his|her) dna|dna|naturally|biologically|genetically|born to|meant to|supposed to)\b', t):
        return 1
    if re.search(r'\b(women|girls|females)\b\s+(are|are so|are too|can be)\s+(complicated|emotional|dramatic|crazy|irrational|weak|inferior|hormonal|moody|clueless|bad at|nagging|too much)\b', t):
        return 1
    if re.search(r'\b(men|males|guys)\b.{0,20}\b(lack|are so|are too|are)\b.{0,25}\b(self-awareness|self awareness|emotional|clueless|incompetent|simple|aggressive|pigs|stupid|unable|useless)\b', t):
        return 1
    if re.search(r'\b(women|girls|females)\b.{0,40}\b(cook|clean|sew|nurture|serve)\b.{0,40}\b(dna|naturally|supposed|meant|should|need to)\b', t):
        return 1
    return -1



def lf_new_sexist_gender_norm_policing(text):
    import re
    t = text.lower()
    if re.search(r"\btoo\s+[a-z]+\s+for\s+(a|an)\s+(girl|woman|female|lady)\b", t):
        return 1
    if re.search(r"\breal\s+(men|women|girls|guys|ladies)\b\s+(don'?t|do|should|must|never|always|have to|need to)\b", t):
        return 1
    if re.search(r"\b(girl|girls|woman|women|female|females|men|man|guys|boys)\b\s+(should|shouldn'?t|must|mustn'?t|can'?t|cannot|are not allowed to|aren'?t allowed to)\b.{0,45}\b(say|wear|act|look|play|do|be|have|talk|walk|dress|behave|fight|work|drive|lead)\b", t):
        if not re.search(r"\b(equal|same|right|allowed to do anything|can do anything|should be able|ashamed|afraid|allowed to be|embrace|express)\b", t):
            return 1
    if re.search(r"\b(men|women)\s+only\b", t):
        return 1
    if re.search(r"\b(run|throw|fight|cry|hit|play|scream|gossip|dress)\s+like\s+a\s+girl\b", t):
        return 1
    if re.search(r"\b(not|never|don'?t|doesn'?t)\s+(attracted|into|interested)\s+(to|in)?\s*(women|girls|females)\s+who\b", t):
        return 1
    return -1

def lf_new_nonsexist_equality_respect(text):
    import re
    t = text.lower()
    if re.search(r"\b(equal|same)\s+(rights?|pay|opportunit(?:y|ies)|treatment|respect)\b", t) and re.search(r"\b(women|woman|girls?|men|man|gender)\b", t):
        if not re.search(r"\b(not|no|never|against)\s+equal\b", t):
            return 0
    if re.search(r"\b(woman|women|girl|girls|she)\b.{0,50}\b(can|cannot|can'?t|is able to|are able to|achieve|succeed|do)\b.{0,35}\b(as much|as good|as strong|as smart|as capable|just as)\b.{0,45}\b(man|men|boy|boys|he)\b", t):
        if re.search(r"no\s+good\s+reason|no\s+reason|if\s+she\s+wants|if\s+they\s+want", t):
            return 0
        if not re.search(r"(cannot|can'?t|don'?t|do not|doesn'?t|not|never|weak|inferior|stupid)\b", t):
            return 0
    if re.search(r"\b(mistreat|abuse|disrespect|oppress)\b.{0,35}\b(woman|women|girl|girls|female)\b", t) and re.search(r"\b(right|respect|dignity|human|equal)\b", t):
        return 0
    if re.search(r"\b(woman|women|girls?)\s+(deserve|deserves|should\s+have|must\s+have)\b.{0,35}\b(respect|equal|freedom|rights?|opportunit|voice|dignity|human)\b", t):
        return 0
    if re.search(r"\b(right|deserve|treated)\b.{0,35}\blike\s+a\s+(man|human|person)\b", t) and re.search(r"\b(woman|women|girl)\b", t):
        return 0
    if re.search(r"\bas\s+(strong|good|smart|capable|brave|kind|equal)\s+as\b", t) and re.search(r"\b(man|men|boy)\b", t) and re.search(r"\b(woman|women|girl)\b", t):
        if not re.search(r"(can'?t|cannot|not|never|no)\b.{0,30}\bas\s+(strong|good|smart|capable|brave|kind|equal)\b", t):
            return 0
    return -1

def lf_new_sexist_disclaimer_but(text):
    import re
    t = text.lower()
    if not re.search(r"(not\s+(a\s+)?sexist|#?notsexist)", t):
        return -1
    neg = r"(can'?t stand|cannot stand|hate|dislike|sick of|tired of|kys|kill yourself|weird|stupid|dumb|annoying|disgusting|fucking|wankers?|bitches|sluts?)"
    if re.search(r"(not\s+(a\s+)?sexist|#?notsexist)[^.!?]{0,80}\b(but|yet|however|though)\b", t) and re.search(neg, t):
        return 1
    if re.search(r"#?notsexist", t) and re.search(r"(kys|kill yourself|weird|can'?t stand|cannot stand|hate|disgusting|fucking)", t):
        return 1
    return -1

def lf_new_sexist_double_standard(text):
    import re
    t = text.lower()
    if re.search(r"(worse|bad|wrong|shameful|disgusting)\s+(when|if)\s+(a\s+)?(girl|woman|female)\b", t):
        return 1
    if re.search(r"\b(girl|girls|woman|women|female|females)\b.{0,50}\b(fucks?|fucked|sleeps?|sleeping|slept|hooks? up|body count)\b.{0,50}\b(many|multiple|a lot|guys|men|dudes|boys)\b", t):
        if re.search(r"\b(slut|sluts|whore|whores|hoe|hoes|easy|dirty|used|trash|disgusting|shame|worse|wrong|bad|unfaithful|cheat)\b", t):
            return 1
    if re.search(r"\b(girl|girls|woman|women|female|females)\b.{0,40}\b(slut|sluts|whores?|hoes?|for the streets)\b", t):
        return 1
    return -1

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_new_nonsexist_link_women_topic, lf_new_sexist_negative_opinion_women, lf_new_nonsexist_appreciation_lex, lf_new_nonsexist_womens_hashtag, lf_new_sexist_group_generalization, lf_new_nonsexist_mkr_show_talk, lf_new_sexist_role_prescription, lf_new_sexist_first_person_judgment, lf_new_sexist_gender_negative_gen, lf_new_sexist_access_exclusion, lf_new_sexist_role_discomfort, lf_new_sexist_essentialist_trait, lf_new_sexist_gender_norm_policing, lf_new_nonsexist_equality_respect, lf_new_sexist_disclaimer_but, lf_new_sexist_double_standard]
