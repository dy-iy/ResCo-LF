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
    """否认歧视后转折，紧接着针对女性群体发表评论。"""
    import re

    if re.search(r"\bnot (?:to be |being )?sexist[, ]+but\b[^.!?\n]{0,65}"
                 r"\b(?:women|woman|girls?|females?)\b", text.lower()):
        return 1
    return ABSTAIN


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
               r"|kitchen|sandwich|barefoot|real man|make a woman cry|women should|women belong|shouldn'?t|not capable|weaker sex)")
    if re.search(hostile, t):
        return -1
    return 0



def lf_new_nonsexist_context_frame(text):
    import re
    t = text.lower()
    if re.search(r"\b(women|woman|girls?|females?)\b[^.!?]{0,25}\b(can'?t|cannot|shouldn'?t|belong|inferior|are (too|so) (emotional|weak|dumb)|are stupid|kitchen|stay home|make me a sandwich)\b", t):
        return -1
    if "#mkr" in t:
        return 0
    if re.search(r"[—―–]\s*[A-Z]", text):
        return 0
    if re.search(r"\b(treat(ed)?|judge)\b[^.!?]{0,20}\blike a man\b", t):
        return 0
    if re.search(r"\b(mistreat|abuse|disrespect)\w*\s+(a\s+|any\s+)?(woman|women|girls?)\b", t) and re.search(r"\b(right|deserve|should|respect|equal)\b", t):
        return 0
    return -1



def lf_nonsexist_love_woman_value(text):
    import re
    t = text.lower()
    if not re.search(r"\b(women|woman|girls?|ladies)\b", t):
        return -1
    pos = r"(the love of a woman|love of a woman|woman'?s (love|heart|smile|strength|worth|beauty)|love (a )?wom[ae]n|love (women|woman|her)|lucky is the (man|woman)|luckier|unmatched|awaken the love|first love|last love|heart of a woman|women are (amazing|awesome|beautiful|strong|powerful|inspiring|wonderful|incredible|brave|brilliant)|respect women|appreciate women|women deserve|empower\w* women|strong women|beautiful women|incredible women|women can (do|be|achieve|lead))"
    if not re.search(pos, t):
        return -1
    neg = r"(stupid|dumb|idiot|inferior|kitchen|sandwich|barefoot|shut up|slap|beat|bitch|whore|slut|submissive|obey|serve|cook|clean|can'?t drive|shouldn'?t|not equal|less than|worthless|joke|embarrass|irresponsible|petty|weak|emotional|hormon|drama|annoying|sexist|sexis|misogyn|hate)"
    if re.search(neg, t):
        return -1
    return 0



def lf_new_nonsexist_has_link(text):
    import re
    t = text.lower().replace('’', "'").replace('‘', "'")
    if not re.search(r"(https?://|www\.)", t):
        return -1
    if re.search(r"\b(don'?t\s+(like|take|stand)|can'?t\s+stand|should\s+(stick|be\s+seen)|belong\s+in\s+the\s+kitchen|not\s+sexist|stupid|inferior|kitchen|dna)\b", t):
        return -1
    if re.search(r"\b(wrong|bad)\s+(for|of)\b.{0,30}\b(girl|woman|female|boy|man|male)s?\s+to\b", t):
        return -1
    if re.search(r"\b(chores?|housework|cleaning|cooking)\b.{0,40}\b(for|r|4)\s+(men|women|males?|females?|boys?|girls?)\b", t):
        return -1
    if re.search(r"\b(male|white)\s+privilege\b", t):
        return -1
    for m in re.finditer(r"\b(women|girls|females|woman|girl)\b", t):
        win = t[m.end():m.end() + 40]
        if re.search(r"(can'?t|shouldn'?t|inferior|stupid|belong|ruin|wrong)", win):
            return -1
    return 0

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_new_nonsexist_link_women_topic, lf_new_nonsexist_context_frame, lf_nonsexist_love_woman_value, lf_new_nonsexist_has_link]
