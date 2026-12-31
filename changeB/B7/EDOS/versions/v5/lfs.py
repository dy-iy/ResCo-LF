"""EDOS 冷启动规则。围绕对女性的态度和表达投票，歧义时弃权。"""

ABSTAIN = -1


def lf_sexist_generalization(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\b(?:not all|aren't|are not|isn't true|sexist to|wrong to|stop saying|don't think)\b", text
    ):
        return ABSTAIN
    if re.search(
        r"\b(?:women|females|girls)\b[^.!?\n]{0,30}\b"
        r"(?:inferior|stupid|irrational|worthless|incompetent|too emotional|"
        r"dumb|useless|entitled|manipulative|liars|gold diggers|hysterical)\b"
        r"|\b(?:women|females|girls)\b[^.!?\n]{0,28}\b(?:only|just|all they)\s+"
        r"(?:want|care about|look for|value)\s+(?:money|attention|status|rich men)\b",
        text,
    ):
        return 1
    return ABSTAIN





def lf_sexist_exclusion(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(r"\b(?:disagree|ridiculous|sexist|wrong to|used to think)\b", text):
        return ABSTAIN
    if re.search(
        r"\b(?:women|females|girls)\s+(?:(?:really|just|simply)\s+)?"
        r"(?:should not|shouldn't|must not|mustn't|cannot|can't)\s+"
        r"(?:vote|work outside (?:the |their )?home|lead|hold office|make decisions|"
        r"have rights|be (?:leaders|allowed to vote))\b",
        text,
    ):
        return 1
    return ABSTAIN


def lf_not_sexist_equal_rights(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(r"\b(?:don't|do not|never|obviously not)\s+(?:think|believe|agree|support)\b", text):
        return ABSTAIN
    if re.search(
        r"\bwomen\s+(?:deserve|should have|have)\s+(?:equal|(?:exactly )?the same)\s+"
        r"(?:rights|opportunities|pay)\b"
        r"|\b(?:i (?:fully )?support gender equality|women and men (?:are|should be treated as) equal)\b",
        text,
    ):
        return 0
    return ABSTAIN


def lf_not_sexist_condemnation(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\b(?:stop (?:blaming|harassing|abusing|hating) women|"
        r"(?:misogyny|sexism) is (?:wrong|unacceptable)|"
        r"women are not inferior|(?:that's|that is|this is) (?:blatantly )?(?:misogynistic|sexist)|"
        r"nothing justifies (?:sexual harassment|abusing women))\b",
        text,
    ):
        return 0
    return ABSTAIN


def lf_not_sexist_individual_praise(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(r"\b(?:but|except|despite|for a woman|for a girl)\b", text):
        return ABSTAIN
    if re.search(
        r"\b(?:she (?:is|was)|she's|her work is)\s+(?:(?:a|an|very|really)\s+)?"
        r"(?:great|talented|excellent|brilliant|amazing|intelligent|smart|capable|successful)\b"
        r"|\bshe (?:did|does) (?:a|an) (?:great|excellent|amazing) job\b",
        text,
    ):
        return 0
    return ABSTAIN


def lf_sexist_gender_slurs(text):
    import re

    text = text.lower().replace("’", "'")
    if re.search(r"\b(?:don't call|do not call|stop calling|not all|misogynistic|sexist|he said|she said)\b", text):
        return ABSTAIN
    if re.search(r"\b(?:femoids?|roasties|thots?)\b", text):
        return 1
    if re.search(r"\b(?:women|females|girls|she|her)\b[^.!?\n]{0,45}\b(?:bitches|whores|sluts)\b", text):
        return 1
    return ABSTAIN


def lf_not_sexist_neutral_conversation(text):
    """短求证问题或简单回应，出现性别或攻击线索时弃权。"""
    import re

    text = text.strip().lower().replace("’", "'")
    if re.search(
        r"\b(?:women|woman|girls|girl|females?|wives|wife|she|her|"
        r"sex(?:ist|ism)?|misogyn\w*|femin\w*|bitch\w*|slut\w*|whore\w*|"
        r"stupid|dumb|idiot\w*|hate)\b",
        text,
    ):
        return ABSTAIN
    if len(text) > 180:
        return ABSTAIN
    if re.search(
        r"(?:^|[.!?]\s+)(?:what|why|how|where|when|who|which|can|could|do|does|did|"
        r"is|are|have|has|would|will)\b[^.?!\n]{4,120}\?$",
        text,
    ) or re.fullmatch(
        r"(?:thanks|thank you|good point|i see what you mean|that makes sense)"
        r"(?:\s+(?:a lot|for (?:sharing|explaining|clarifying)))?[.!]?"
        r"|(?:i|we)\s+(?:think|guess|hope|remember|prefer)\b[^.?!\n]{10,65}[.!]?",
        text,
    ):
        return 0
    if re.search(
        r"\b(?:read|watched|played|listened to|enjoyed|recommend)\b[^.!?\n]{0,26}"
        r"\b(?:book|article|movie|film|game|song|podcast|video)\b",
        text,
    ):
        return 0
    return ABSTAIN


def lf_sexist_targeted_insult(text):
    """直接对女性或第二人称使用具有性别指向的辱称。"""
    import re

    text = text.lower().replace("’", "'")
    if re.search(
        r"\b(?:don't call|do not call|stop calling|you can't call|sexist|misogyn\w*|he said|she said)\b",
        text,
    ):
        return ABSTAIN
    if re.search(
        r"\b(?:she(?:'s| is)|(?:that|this) (?:woman|girl) is)\s+"
        r"(?:(?:a|the|such|just|fucking|stupid|crazy|little|dumb)\s+){0,4}"
        r"(?:bitch|cunt|slut|whore|thot)\b"
        r"|\byou\s+(?:(?:are|a|such|fucking|stupid|little)\s+){0,4}(?:slut|whore|thot)\b",
        text,
    ):
        return 1
    return ABSTAIN




def lf_not_sexist_url_gender_no_insult(text):
    import re
    t = text.lower().replace("\u2019", "'")
    if not re.search(r"https?://|\[url\]|\burl\b", t):
        return -1
    if re.search(r"\b(?:bitch(?:es|y)?|cunt(?:s)?|whore(?:s)?|slut(?:s|ty)?|pussy(?:s|sies)?|skank(?:s)?|thot(?:s)?|hoe(?:s)?|hooker(?:s)?|slag(?:s)?|tramp(?:s)?|harlot(?:s)?|bimbo(?:s)?|wench(?:es)?|hag(?:s)?|shrew(?:s)?|crone(?:s)?|spinster(?:s)?|harridan(?:s)?|cat\s+lady|feminazi(?:s)?|femoids?|roastie(?:s)?|landwhale(?:s)?|gold\s*digger(?:s)?|breeder(?:s)?|rape\s*toy|sex\s*object|dumb\s+blonde|bastard(?:s)?|dick(?:s|head)?)\b", t):
        return -1
    if re.search(r"\b(?:nasty|stupid|ugly|dumb|inferior|irrational|emotional|hysterical|creepy|crazy|worthless|disgusting|subhuman|fat|drunk|moronic|naive)\b[^.!?\n]{0,35}\b(?:women|woman|girls?|female|ladies|lady|she|her|wife|wives)\b|\b(?:women|woman|girls?|female|ladies|lady|she|her|wife|wives)\b[^.!?\n]{0,35}\b(?:nasty|stupid|ugly|dumb|inferior|irrational|emotional|hysterical|creepy|crazy|worthless|disgusting|subhuman|fat|drunk|moronic|naive)\b", t):
        return -1
    if re.search(r"\b(?:women|woman|girls?|females?|wives?|she|her)\b[^.!?\n]{0,40}\b(?:are\s+the\s+(?:reason|problem|cause)|ruin\w*|destroy\w*|doomed|extinction|inferior|worthless|the\s+problem|to\s+blame)\b", t):
        return -1
    if re.search(r"\b(?:women|woman|girls?|females?)\b[^.!?\n]{0,20}\b(?:are|r)\b[^.!?\n]{0,35}\b(?:all\s+)?(?:mentally\s+ill|children|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging|inferior|stupid|dumb|crazy|emotional|irrational|creepy|the\s+worst|bad|evil|incompetent)\b", t):
        return -1
    if re.search(r"\b(?:ignore|avoid|distrust|don'?t|never\s+trust)\b[^.!?\n]{0,35}\b(?:women|woman|girls?|females?)\b|\b(?:women|woman|girls?|females?)\b[^.!?\n]{0,25}\b(?:should\s+be\s+ignored|should\s+be\s+avoided|can\s+be\s+ignored)\b", t):
        return -1
    if re.search(r"\b(?:woman|women|girl|female)\b[^.!?\n]{0,25}\b(?:boss|leader|manager|driver|president|ceo)\b[^.!?\n]{0,20}(?:they|she|they\.re|she\.s)\b[^.!?\n]{0,25}\b(?:the\s+worst|bad|incompetent|awful|terrible|stupid|crazy|emotional|irrational)\b", t):
        return -1
    if re.search(r"\b(?:kill|beat|rape|stone[ds]?|death|shoot|hit)\b[^.!?\n]{0,30}\b(?:women|woman|girls?|female|she|her)\b|\b(?:women|woman|girls?|female|she|her)\b[^.!?\n]{0,30}\b(?:kill|beat|rape|stone[ds]?|death|shoot|hit)\b", t):
        return -1
    if re.search(r"\b(?:women|woman|girl|girls|female|she|her|lady|ladies|wife)\b", t):
        return 0
    return -1

def lf_sexist_derogatory_female_terms(text):
    import re
    t = text.lower()
    if re.search(r'\b(wench|harpy|shrew|skank|thot|hoe|hag|feminazi|femoid|roastie|landwhale|gold\s*digger|basic\s*bitch|old\s*hag|nasty\s+(woman|women|girl|bitch)|stupid\s+(woman|women|girl|bitch)|ugly\s+(woman|women|girl|bitch))\b', t):
        return 1
    return -1

def lf_not_sexist_supportive_lexicon(text):
    import re
    t = text.lower()
    if not re.search(r'\b(women|woman|girl|girls|female|she|her|lady|ladies|wife|mother|daughter)\b', t):
        return -1
    slurs = ['bitch','cunt','whore','slut','pussy','skank','thot','hoe','wench','hag','feminazi','femoid','roastie','bastard','dick','fuck','shit']
    if any(s in t for s in slurs):
        return -1
    if re.search(r'\b(women|woman|girls?)\s+(are|r)\s+(all\s+)?(so\s+|too\s+|just\s+)?(creepy|emotional|crazy|stupid|inferior|objects?|property|toys?|meat|food|cat\s*food|useless|dramatic|nagging)\b', t):
        return -1
    pos = ['thank','thanks','great','good point','well said','agree','respect','support','equal right','womens rights','strong women','love this','best','news','article','report','true','exactly','appreciate','kudos','congrat','yes']
    pc = sum(1 for p in pos if p in t)
    if pc >= 2:
        return 0
    return -1

def lf_not_sexist_citation_context(text):
    import re
    t = text.lower()
    if not re.search(r'#citation|according to|\bstudy\b|\bresearch\b|\bsurvey\b|\breport\b|\barticle\b|\bnews\b', t):
        return -1
    if re.search(r'\b(bitch(?:es)?|cunt(?:s)?|whore(?:s)?|slut(?:s)?|pussy|skank(?:s)?|thot(?:s)?|hoe(?:s)?|wench(?:es)?|hag(?:s)?|shrew(?:s)?|crone(?:s)?|spinster(?:s)?|cat\s+lady|feminazi(?:s)?|femoid(?:s)?|bastard(?:s)?|dick(?:s)?)\b', t):
        return -1
    if re.search(r'\b(nasty|stupid|dumb|dumbass|ugly|inferior|irrational|emotional|hysterical|creepy|crazy|worthless|disgusting|subhuman|mentally ill)\b[^.!?\n]{0,35}\b(women|woman|girls?|female|she|her|lady|wife)\b|\b(women|woman|girls?|female|she|her|lady|wife)\b[^.!?\n]{0,35}\b(nasty|stupid|dumb|dumbass|ugly|inferior|irrational|emotional|hysterical|creepy|crazy|worthless|disgusting|subhuman|mentally ill)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|females?)\b[^.!?\n]{0,20}\b(are|r)\b[^.!?\n]{0,35}\b(all\s+)?(mentally ill|children|objects?|property|toys?|meat|food|useless|dramatic|nagging|inferior|stupid|dumb|crazy|emotional|irrational|creepy|the worst|bad|evil|incompetent)\b', t):
        return -1
    if re.search(r'\b(she|her|woman|women|girl|female)\b[^.!?\n]{0,50}\b(should|must|deserves? to|needs to)\b[^.!?\n]{0,30}\b(be stoned|die|be killed|be beaten|be raped|submit|obey|shut up)\b', t):
        return -1
    if re.search(r'\b(if only|only)\b[^.!?\n]{0,25}\b(white\s+)?men\b[^.!?\n]{0,25}\b(vote|voted|voting|rule|lead)\b', t):
        return -1
    if re.search(r'\b(women|female)\b[^.!?\n]{0,20}\b(suffrage|vote|voting)\b[^.!?\n]{0,50}\b(ruin\w*|destroy\w*|disaster|bad|wrong|leftward|precipitat\w*)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls?|female|she|her)\b', t):
        return 0
    return -1



def lf_sx_miso_context_lex(text):
    import re
    t = text.lower()
    female = re.search(r"\b(women|woman|girls?|she|her|hers|lady|ladies|female|females|chick|chicks)\b", t)
    slurs = r"(bitch|bitches|bitchy|cunt|cunts|whore|whores|slut|sluts|skank|skanks|thot|thots|hoe|hoes|pussy|pussies|femoid|femoids|roastie|roasties|landwhale|gold\s*digger|attention\s*whore|cum\s*dumpster|rape\s*toy|breeder)"
    slur_hits = re.findall(r"\b" + slurs + r"\b", t)
    phrase = re.search(r"(make\s+me\s+a\s+sandwich|know\s+your\s+place|back\s+to\s+the\s+kitchen|women\s+belong\s+(in|on|to)|she\s+needs\s+a\s+rope|belong\s+on\s+a\s+cross|empty\s+husk|worthless\s+woman|put\s+her\s+in\s+her\s+place)", t)
    if not slur_hits and not phrase:
        return -1
    if not female and len(set(slur_hits)) < 2:
        return -1
    if re.search(r"\b(not|isn'?t|ain'?t|never|don'?t\s+call|shouldn'?t\s+call|stop\s+calling)\s+(a\s+|an\s+|the\s+)?(bitch|cunt|whore|slut|skank|thot|hoe|pussy)\b", t):
        return -1
    if re.search(r"\b(misogyn|sexist|disgusting\s+(that|to)|wrong\s+to\s+call|shouldn'?t\s+say)\b", t):
        return -1
    return 1

def lf_sx_general_women_negative(text):
    import re
    t = text.lower()
    if re.search(r"\b(women|females|girls|woman)\s+(are|r|is|=)\s+(so\s+|just\s+|all\s+|such\s+|really\s+|too\s+|very\s+|also\s+|like\s+)?(creepy|shallow|stupid|dumb|inferior|harmful|evil|objects|property|toys|cat\s+food|whores|sluts|bitches|good\s+for\s+nothing|useless|disposable|worthless|nagging|hysterical|emotional|irrational|crazy|insane|bad|the\s+problem|the\s+worst)\b", t):
        return 1
    if re.search(r"\b(everything|anything|all)\s+(women|females|girls)\s+(do|are|say|want)\b.{0,30}\b(sexist|wrong|stupid|bad|shallow|ruin|destroy|problem)\b", t):
        return 1
    if re.search(r"\b(women|females|girls)\b.{0,20}\b(are|r)\b.{0,25}\b(cat\s+food|meat|objects|property|toys|tools|disposable|worthless|trash|garbage)\b", t):
        return 1
    return -1

def lf_ns_men_or_casual_advice(text):
    import re
    t = text.lower()
    if re.search(r"\b(bitch|cunt|whore|slut|skank|thot|pussy|femoid|roastie)\b", t):
        return -1
    if re.search(r"\b(women|woman|girls?|females?)\s+(are|r|is)\s+(so\s+|just\s+|all\s+|such\s+)?(shallow|stupid|dumb|inferior|creepy|objects|property|worthless|useless|crazy|hysterical|irrational)\b", t):
        return -1
    if re.search(r"\bmen\s+(are|r)\s+(so\s+|just\s+|all\s+|obsessed|trash|garbage|stupid|awful|terrible|the\s+worst|bad)\b", t):
        return 0
    if re.search(r"\bjust\s+(go|do|tell|ask|text|move\s+on|ignore|be|say|talk|try)\b", t) and re.search(r"\b(she|her|him|he|they)\b", t):
        return 0
    return -1



def lf_ns_profanity_no_gender_target(text):
    import re
    t = text.lower()
    if not re.search(r'\b(fuck|fucking|fucked|fuckin|shit|shitty|bullshit|damn|goddamn|hell|asshole|crap)\b', t):
        return -1
    if re.search(r'\b(bitch|bitches|cunt|cunts|whore|whores|slut|sluts|pussy|thot|thots|skank|skanks|hoe|hoes|femoid|femoids|roastie|roasties|foid|foids|landwhale|landwhales|gold\s*digger|attention\s*whore|cum\s*dumpster|rape\s*toy|breeder|breeders)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls|girl|females|female)\b[^.!?\n]{0,25}\b(are|is)\b', t):
        return -1
    if re.search(r'\b(she|her|a woman|a girl|a female)\b[^.!?\n]{0,30}\b(stupid|dumb|crazy|idiot|moron|bitch|whore|slut|useless|worthless|inferior)\b', t):
        return -1
    if re.search(r'\b(sexist|sexism|misogyny|misogynist|feminism|feminist|gender)\b', t):
        return -1
    if re.search(r'\b(?:wife|wives|women|woman|girls?|females?)\b[^.!?\n]{0,40}\b(?:cheat(?:ing|s|ed)?|stays?\s+at\s+home|gold\s*digger|slut\w*|whore\w*|inferior|worthless|stupid|dumb|manipulative|crazy|irrational|hypergam\w*|primitive|monkey\s*brain)\b', t):
        return -1
    if re.search(r'\b(?:female|women|woman)\s+(?:re?ationalization|rationalization|logic|thinking|reasoning|nature|brain|mind|behavior)\b', t):
        return -1
    if re.search(r'\b(?:her|she|women|woman|girls?|female)\b[^.!?\n]{0,40}\b(?:kill|killed|murder|murdered|die|dead|rape|raped|beat|shoot|shot|stab|hurt|harm|attack)\b', t):
        return -1
    return 0

def lf_sx_women_commodity_cynicism(text):
    import re
    t = text.lower()
    if re.search(r'(gold ?diggers?|golddiggers?|for the streets|branch ?swing\w*|hypergam\w*|beta bucks?|betabux|cock carousel|alpha widow|damaged goods|roastie|femoid|landwhale|butterface|make me a sandwich|belong in the kitchen|barefoot and pregnant|women (just |only )?want (money|status|attention|bad boys?|nice guys?)|women want what other|women are for (sex|men)|women exist (to|for) (serve|please)|wall at (25|30|35)|after the wall|women (just |only )?want a (chad|real man)|see a chad|how whoreish|women are (all )?escorts?)', t):
        return 1
    if re.search(r'\b(women|girls|females|woman|girl)\b[^.!?\n]{0,35}\b(should|must|need to|have to)\b[^.!?\n]{0,35}\b(shut (up|their)|obey|serve|submit|stay (home|quiet|in)|make (me )?a sandwich|cook|clean|be (seen|quiet|controlled|put in))\b', t):
        return 1
    if re.search(r'\b(women|girls|females)\s+(are|is)\s+(just\s+|only\s+)?(objects?|property|sex toys?|baby ?machines?|brood ?mares?|inferior|servants?|possessions?)\b', t):
        return 1
    if re.search(r'\b(women|girls|females|she)\b[^.!?\n]{0,50}\b(hit the wall|over the wall|past the wall|expired|old and used|used up)\b', t):
        return 1
    return -1

def lf_sx_all_women_negative_pred(text):
    import re
    t = text.lower()
    quant = r'\b(all|every|most|any|every single|all the)\s+(women|females|girls|woman|female)\b'
    neg = r'(stupid|dumb|crazy|insane|inferior|emotional|irrational|manipulative|hypocrit\w*|shallow|vain|liars?|lying|cheat\w*|escorts?|whores?|sluts?|bitches?|gold ?diggers?|objects?|property|useless|worthless|disgusting|trash|trashy|garbage|awful|terrible|worse|worst|retarded|parasites?|leech\w*|only (want|need|care)|want (money|attention|status|bad boys?)|always (cry|complain|want|need|lie)|never (happy|satisfied)|don.?t (know|understand|think)|can.?t (drive|think|logic)|belong|should (be|shut|stay|serve)|need to be (controlled|put|told)|are for|love (money|status|dick|cock|chad)|like (money|status|bad boys)|ruin\w*|destroy\w*|whoreish)'
    if re.search(quant + r'[^.!?\n]{0,150}' + neg, t):
        return 1
    if re.search(neg + r'[^.!?\n]{0,110}' + quant, t):
        return 1
    if re.search(r'\b(women|females|girls)\s+(are|is)\s+(all\s+)?(whores?|sluts?|escorts?|gold ?diggers?|objects?|property|inferior|stupid|dumb|worthless|trash|garbage|disgusting|crazy|insane|emotional|irrational|manipulative|hypocrit\w*|shallow|vain|liars?)\b', t):
        return 1
    if re.search(r'\b(women|females|girls)\s+(always|constantly|usually|often|only|just)\s+(want|need|lie|complain|cry|cheat|ruin|destroy|manipulate|fake|take)\b', t):
        return 1
    if re.search(r'\b(women|females|girls)\s+want\s+(what other|money|attention|status|chad|cock|dick|bad boys?|nice guys?)\b', t):
        return 1
    if re.search(r'\b(women|females|girls)\b[^.!?\n]{0,70}\b(whoreish|whorey|slutty|hoeing|thotting)\b', t):
        return 1
    if re.search(r'\b(a woman|a girl|a female|females?|women|girls)\b[^.!?\n]{0,60}\b(classic|typical|just|such a)\b[^.!?\n]{0,40}\b(cry|whine|complain|manipulate|seduce|trap)\b', t):
        return 1
    return -1

def lf_ns_first_person_female(text):
    import re
    t = text.lower()
    if not re.search(r'(\b(i.?m|i am|im|as)\s+(a\s+)?(woman|female|girl|lady|mother|mom|wife|girlfriend)\b|\bfemale here\b|\bwoman here\b|\bwhen i was a (girl|woman|teen)\b|\bas a woman\b|\bas a female\b|\b([1-5][0-9])\s*(f|female|woman|girl)\b)', t):
        return -1
    if re.search(r'\b(bitch|bitches|cunt|cunts|whore|whores|slut|sluts|pussy|thot|thots|skank|hoe|hoes|femoid)\b', t):
        return -1
    if re.search(r'\b(women|woman|girls|girl|females|female)\s+(are|is)\s+(all\s+|so\s+|too\s+|really\s+|just\s+)?(stupid|dumb|crazy|inferior|emotional|irrational|worthless|objects?|property|whores?|sluts?|trash|disgusting)\b', t):
        return -1
    if re.search(r'\b(belong|shut up|sandwich|kitchen|barefoot|pregnant)\b', t):
        return -1
    if re.search(r'\b(sexist|sexism)\b', t):
        return -1
    return 0



def lf_ns_political_news_no_insult(text):
    import re
    t = text.lower()
    political = r"\b(trump|maga|biden|election|elections|government|senate|congress|vote|voters|party|democrat|democrats|republican|republicans|president|news|article|report|policy|politics|political)\b"
    url_mention = r"(\[url\]|https?://|www\.|#\w+|\b\w+\.com\b)"
    if not (re.search(political, t) or re.search(url_mention, t)):
        return -1
    if re.search(r"\b(bitch|bitchy|cunt|slut|sluts|whore|whores|whoring|thot|thots|femoid|roastie|rape|raped|kitchen|sandwich|submissive|inferior|gold\s?digger|body\s+count|for\s+the\s+streets)\b", t):
        return -1
    if re.search(r"\b(women|woman|girls|girl|she|her|female|females)\b[^.!?]{0,40}\b(should|must|deserve|belong|owe|are\s+only|are\s+just|can'?t|cannot)\b", t):
        return -1
    if len(t.strip()) < 20:
        return -1
    return 0

def lf_ns_supportive_short_conversation(text):
    import re
    t = text.lower().strip()
    if len(t) > 180:
        return -1
    if re.search(r"\b(bitch|cunt|slut|whore|thot|femoid|roastie|rape|kitchen|sandwich|inferior|owe\s+men|for\s+the\s+streets|body\s+count)\b", t):
        return -1
    if re.search(r"\b(women|woman|girls|female|females)\s+(are|belong|should|deserve|owe)\b", t):
        if not re.search(r"\b(women|woman|girls)\s+(should|deserve)\s+(respect|be\s+respected|equal|rights)\b", t):
            return -1
    support = r"(\bgood\s+for\s+(her|him|them|you)\b|\bwell\s+said\b|\bi\s+agree\b|\byes,?\s+exactly\b|\bexactly\s+this\b|\bthank\s+you\b|\bthanks\s+for\b|\bfair\s+enough\b|\bmakes\s+sense\b|\bnot\s+a\s+big\s+deal\b|\bjust\s+mirror\s+her\b|\bdon'?t\s+overinvest\b|\bmove\s+on\b|\bshe'?s\s+not\s+interested\b|\brespect\s+(her|women|boundaries)\b|\bcommunicate\s+(with\s+her|better)\b|\bset\s+boundaries\b|\bconsent\b)"
    if re.search(support, t):
        return 0
    if len(t) <= 40 and re.search(r"^(yes|yeah|yep|no|nope|agreed|true|exactly|good|nice|cool|ok|okay)[\s!.]*$", t):
        return 0
    return -1

LFS = [lf_sexist_generalization, lf_sexist_exclusion, lf_not_sexist_equal_rights, lf_not_sexist_condemnation, lf_not_sexist_individual_praise, lf_sexist_gender_slurs, lf_sexist_targeted_insult, lf_not_sexist_neutral_conversation, lf_not_sexist_url_gender_no_insult, lf_sexist_derogatory_female_terms, lf_not_sexist_supportive_lexicon, lf_not_sexist_citation_context, lf_sx_miso_context_lex, lf_sx_general_women_negative, lf_ns_men_or_casual_advice, lf_ns_profanity_no_gender_target, lf_sx_women_commodity_cynicism, lf_sx_all_women_negative_pred, lf_ns_first_person_female, lf_ns_political_news_no_insult, lf_ns_supportive_short_conversation]
