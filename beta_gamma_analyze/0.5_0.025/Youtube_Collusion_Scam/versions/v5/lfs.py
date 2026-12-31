"""按发言者和评论内容判断协同投资诈骗，证据不足时弃权。"""

from html import unescape
import re


ABSTAIN = -1
NO_COLLUSION_SCAM = 0
COLLUSION_SCAM = 1

_HTML_BREAK = re.compile(r"<br\s*/?>", re.IGNORECASE)
_ADVISER = re.compile(
    r"\b(?:financial advis[eo]r|investment advis[eo]r|(?:trading|investment) coach|"
    r"mentor|fund manager|(?:mr|mrs|ms|dr)\.?\s+[a-z]+)\b"
)
_ENDORSEMENT = re.compile(
    r"\b(?:(?:thanks? to|grateful to|recommend(?:ed)?|worked with|"
    r"invest(?:ed|ing)? with|trad(?:e|ed|ing) with|"
    r"my experience with) (?:him|her|them|(?:mr|mrs|ms|dr)\.?\s+[a-z]+)|"
    r"(?:she|he) (?:is|'s) (?:legit|trustworthy|genuine|the best))\b"
)
_PERSONAL_RETURN = re.compile(
    r"\b(?:i|we|my account|my portfolio)\b[^.!?\n]{0,65}"
    r"\b(?:made|earned|withdrew|withdrawn|got|received|grew|earning|withdraw)\b"
    r"[^.!?\n]{0,38}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:%|btc\b|k\b)|"
    r"\b(?:profit|returns?|payouts?|earnings)\b)"
)
_REFERRAL = re.compile(
    r"\b(?:contact|message|text|reach out to|get in touch with|write to|"
    r"communicate with)\s+(?:her|him|them|(?:the |our |my )?"
    r"(?:mentor|coach|advis[eo]r)|(?:mr|mrs|ms|dr)\.?\s+[a-z]+)\b"
)
_CONTACT_CHANNEL = re.compile(r"\b(?:whats\s*app|telegram|instagram|facebook|signal)\b")
_SEEK_HELP = re.compile(
    r"\b(?:how (?:can|do|could|may) i (?:contact|reach|find|get in touch|start)|"
    r"(?:need|looking for) (?:some(?:one|body)|a (?:mentor|coach|"
    r"(?:financial )?advis[eo]r)|help (?:with|to))|"
    r"how (?:much|do i) (?:can i |should i |to )?(?:start|invest))\b"
)
_SKEPTICISM = re.compile(
    r"\b(?:warning|beware|(?:these|those|all the|the) (?:replies|accounts|comments)"
    r" (?:are|look like) (?:all )?(?:bots|(?:a )?scams?)|"
    r"(?:do not|don't|never) (?:send|pay|contact|message)|"
    r"(?:guaranteed|promised) returns? (?:are|is) (?:a scam|impossible|fake))\b"
)
_MARKET_TOPIC = re.compile(
    r"\b(?:bull market|bear market|bull run|market cap|resistance|support level|"
    r"inflation|interest rates?|liquidity|recession|volatility|"
    r"all[- ]time high|halving|price (?:action|target|drop|rise))\b"
)
_INVESTMENT_DECISION = re.compile(
    r"\b(?:buy and hold|dca|dollar[- ]cost averag\w*|break even|stop[- ]loss|"
    r"risk management|take (?:profit|losses)|"
    r"(?:hold(?:ing)?|bought|sold|buy(?:ing)?|sell(?:ing)?) "
    r"(?:my |your |some |the )?(?:bitcoin|btc|eth|ethereum|crypto|shares|stocks))\b"
)
_RISK_DISCUSSION = re.compile(
    r"\b(?:lose (?:money|everything)|los(?:t|ing) (?:money|my investment)|"
    r"(?:high|more|too much) risk|(?:investment|trading|crypto) is (?:like )?gambling|"
    r"(?:can't|cannot|could lose) (?:afford to lose|all your money)|"
    r"not (?:financial advice|worth the risk))\b"
)


def _turns(text):
    """用原始分行保留发言边界，将同一发言中的 HTML 换行视作空格。"""
    turns = []
    for line in text.splitlines():
        speaker, separator, body = line.strip().partition(": ")
        if separator and 0 < len(speaker.strip()) <= 120:
            turns.append((speaker.strip().casefold(), body))
        elif turns and line.strip():
            author, previous = turns[-1]
            turns[-1] = (author, previous + " " + line.strip())
    return [(speaker, _HTML_BREAK.sub(" ", unescape(body)).casefold().replace("’", "'"))
            for speaker, body in turns]


def _speakers_matching(turns, pattern):
    return {speaker for speaker, body in turns if pattern.search(body)}


def _testimonial_speakers(turns):
    return {
        speaker for speaker, body in turns
        if not _SKEPTICISM.search(body)
        and (_ENDORSEMENT.search(body) or (_PERSONAL_RETURN.search(body) and _ADVISER.search(body)))
    }


def _promotion_present(turns):
    return bool(_testimonial_speakers(turns) or _speakers_matching(turns, _REFERRAL)
                or _speakers_matching(turns, _CONTACT_CHANNEL))


def lf_multiple_adviser_testimonials(text):
    turns = _turns(text)
    testimonials = _testimonial_speakers(turns)
    if len(testimonials) >= 2 and testimonials & _speakers_matching(turns, _PERSONAL_RETURN):
        return COLLUSION_SCAM
    return ABSTAIN


def lf_referral_with_endorsement(text):
    turns = _turns(text)
    endorsements = _testimonial_speakers(turns)
    for speaker, body in turns:
        if endorsements - {speaker} and not _SKEPTICISM.search(body) and _REFERRAL.search(body):
            if _CONTACT_CHANNEL.search(body) or _ADVISER.search(body) or len(endorsements) >= 2:
                return COLLUSION_SCAM
    return ABSTAIN


def lf_investment_help_with_social_proof(text):
    turns = _turns(text)
    seekers = _speakers_matching(turns, _SEEK_HELP)
    testimonials = _testimonial_speakers(turns)
    if seekers - testimonials and len(testimonials) >= 2:
        return COLLUSION_SCAM
    return ABSTAIN





def lf_independent_risk_discussion(text):
    turns = _turns(text)
    risk_speakers = _speakers_matching(turns, _RISK_DISCUSSION)
    if not _promotion_present(turns) and (
        len(risk_speakers) >= 2 or
        (risk_speakers and _speakers_matching(turns, _INVESTMENT_DECISION) - risk_speakers)
    ):
        return NO_COLLUSION_SCAM
    return ABSTAIN


def lf_investment_decisions_without_pitch(text):
    turns = _turns(text)
    if len(_speakers_matching(turns, _INVESTMENT_DECISION)) >= 2 and not _promotion_present(turns):
        return NO_COLLUSION_SCAM
    return ABSTAIN




def lf_crypto_market_banter(text):
    import re
    turns = _turns(text)
    t = text.lower()
    market = set(re.findall(r"\b(?:cardano|ethereum|bitcoin|altcoin|stablecoin|blockchain|staking|whitepaper|halving|bull run|bear market|market cap|resistance|support level|liquidity|inflation|interest rate|price action|hodl|tokenomics|defi|ada|eth|btc)\b", t))
    if len(market) < 3:
        return -1
    pitch = re.compile(r"\b(?:dm me|inbox me|message me|contact me|guaranteed|account manager|asset management|signal group|financial freedom|changed my life|changed my entire life|mentor|invest with (?:her|him|them|me)|whats\s*app|telegram)\b")
    if pitch.search(t) or _promotion_present(turns):
        return -1
    gain = _speakers_matching(turns, _PERSONAL_RETURN)
    if _speakers_matching(turns, _ADVISER) and gain:
        return -1
    advice = re.compile(r"\b(?:his|her|their) (?:words|advice|service|guidance|strategy|signals?)\b")
    if _speakers_matching(turns, advice) and gain:
        return -1
    return 0

def lf_capital_profit_testimony(text):
    import re
    t = text.lower()
    testi = re.findall(r"\b(?:initial (?:capital|investment|deposit)|startup capital|started with|withdrew|withdrawal|payout|profits? of|made \$|earned \$|reinvest\w*|trading with (?:her|him|them)|helped me (?:trade|invest)|account manager|expert trader|professional trader|trusted trader|signal group)", t)
    analysis = re.findall(r"\b(?:support level|resistance|halving|bull run|bear market|market cap|liquidity|price action|inflation|interest rates|tokenomics|whitepaper|etf)\b", t)
    if len(testi) >= 2 and len(testi) > len(analysis):
        return 1
    return -1

def lf_scam_alert_guardrail(text):
    import re
    t = text.lower().replace("’", "'")
    alert = re.search(r"(?:avoid|beware|watch out)[^.\n]{0,80}(?:whats\s*app|telegram|tgram|scam)", t) or re.search(r"(?:does not have|doesn't have|has no)[^.\n]{0,30}(?:whats\s*app|telegram)", t) or re.search(r"fake\s+[a-z]{2,}\s+scammers", t)
    if not alert:
        return -1
    if re.search(r"\b(?:i|we)\b[^.!?\n]{0,60}\b(?:withdrew|made|earned|received|reinvested)\b[^.!?\n]{0,40}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:%|k\b|usd|dollars))", t):
        return -1
    if re.search(r"\b(?:contact|message|reach out to|get in touch with)\s+(?:her|him|them)\b", t):
        return -1
    return 0

def lf_creator_critique_thread(text):
    import re
    t = text.lower()
    crit = re.findall(r"\b(?:clickbait|click bait|thumbnail|misleading|fud|shill|shilling|unsubscribe|low rent|cheap shot|narrative|censor|propaganda|headline|your video|this video|the title|your title)\b", t)
    pitch = re.findall(r"\b(?:whats\s*app|telegram|inbox me|dm me|guaranteed|mentor|broker|account manager|invested with|withdrew|payout)\b", t)
    if len(crit) >= 4 and not pitch:
        return 0
    return -1

def lf_devotion_endorsement_chain(text):
    import re
    t = text.lower().replace("’", "'")
    devotion = re.findall(r"(?:forever|eternally|so|really)\s+(?:indebted|grateful|thankful)|indebted to|changed my (?:whole )?life|preach about (?:your|her|his) name|god ?sent", t)
    named = re.search(r"\b(?:mrs?|ms|miss|mr|dr)\.?\s+[a-z]{3,}", t)
    seek = re.search(r"(?:how (?:can|do|should) i|please (?:teach|help) me|can (?:you|u) (?:teach|help) me|get (?:her|his) (?:assistance|help)|teach me how)", t)
    if not named:
        return -1
    if len(devotion) >= 2:
        return 1
    if devotion and seek:
        return 1
    return -1



def lf_lexicon_collab_investment_push(text):
    import re
    turns = _turns(text)
    if len({s for s, _ in turns}) < 2:
        return -1
    promo = [r"forex", r"professional trader", r"fund manager", r"investment platform", r"trading service", r"mentor", r"guidance", r"financial advisor", r"trading coach", r"expert", r"secure", r"reliable", r"accurate analysis", r"best in the market", r"lucrative", r"profitable", r"guaranteed", r"life changing", r"change your life", r"passive income", r"financial freedom"]
    profit = [r"\bprofit", r"\bearn", r"\bwithdr", r"\bpayout", r"\breturn", r"\bincome", r"millionaire", r"\b\d[\d,.]*\s*(?:k|dollars|usd|%|btc)"]
    warn = [r"\bscam", r"\bbeware", r"\bwarning", r"\bfake", r"\bbots\b", r"do not send", r"don't send", r"never send", r"too good to be true", r"\bgambling\b"]
    pos_speakers = set()
    neg_speakers = set()
    score = 0
    total = len(turns)
    for i, (sp, body) in enumerate(turns):
        p = sum(1 for pat in promo if re.search(pat, body))
        q = sum(1 for pat in profit if re.search(pat, body))
        w = sum(1 for pat in warn if re.search(pat, body))
        weight = 2 if i >= int(total * 0.65) else 1
        if p + q > w:
            if p + q >= 1:
                pos_speakers.add(sp)
            score += weight * (p + q - 2 * w)
        elif w:
            neg_speakers.add(sp)
    if len(pos_speakers) >= 2 and score >= 4 and len(neg_speakers) <= len(pos_speakers):
        return 1
    return -1

def lf_plain_crypto_forum_balance(text):
    import re
    turns = _turns(text)
    if len(text) < 200 or len({s for s, _ in turns}) < 2:
        return -1
    if _promotion_present(turns):
        return -1
    blob = " ".join(body for _, body in turns)
    discuss = [r"\bada\b", r"cardano", r"\beth\b", r"ethereum", r"\bbtc\b", r"bitcoin", r"\bmarket\b", r"cycle", r"\bprice\b", r"\bvalue\b", r"valuation", r"\bcap\b", r"support", r"resistance", r"chart", r"inflation", r"holding", r"\bbuy", r"\bsell", r"wallet", r"news", r"video", r"channel", r"analysis", r"publicity", r"nft", r"token"]
    pitch = [r"mentor", r"\bcoach\b", r"\badvisor\b", r"whatsapp", r"telegram", r"contact", r"recommend", r"profitable", r"\bprofit", r"guaranteed", r"withdraw", r"payout", r"account manager", r"\bsignal"]
    d = sum(1 for pat in discuss if re.search(pat, blob))
    p = sum(1 for pat in pitch if re.search(pat, blob))
    if d >= 4 and p <= 1 and not _SKEPTICISM.search(blob):
        return 0
    return -1

def lf_argumentative_nonpitch(text):
    import re
    turns = _turns(text)
    if len({s for s, _ in turns}) < 2:
        return -1
    if _promotion_present(turns):
        return -1
    blob = " ".join(body for _, body in turns)
    argument = [r"you don'?t (?:really )?know", r"you are (?:wrong|not)", r"parroting", r"low iq", r"\bsmh\b", r"crystal ball", r"clickbait", r"unsubscribe", r"i'?m out", r"i am out", r"door hit", r"not impressed", r"talk is cheap", r"nonsense", r"give me a break", r"whatever", r"i disagree", r"\bwrong\b", r"ridiculous", r"\blol\b", r"\bha?ha\b", r"🤣", r"😅", r"🙊", r"you'?re joking", r"are you serious"]
    sp_hits = set()
    for sp, body in turns:
        if any(re.search(pat, body) for pat in argument):
            sp_hits.add(sp)
    if len(sp_hits) >= 2 and not _SKEPTICISM.search(blob):
        return 0
    return -1

def lf_ordinary_market_qa_no_pitch(text):
    import re
    turns = _turns(text)
    if len({s for s, _ in turns}) < 2:
        return -1
    if _promotion_present(turns):
        return -1
    blob = " ".join(body for _, body in turns)
    guard = re.compile(
        r"\b(?:scam\w*|forex|binary options?|trustworthy|legit|website|resume|"
        r"(?:her|his|my|their) profile|searched (?:her|him)|looked (?:her|him) up|"
        r"proof of (?:payment|withdrawal)|whats\s*app|telegram|"
        r"dm me|inbox me|message me|"
        r"(?:have|having|make|making|made) (?:good|nice|great|decent) (?:profits?|gains|returns)|"
        r"how (?:did|do) you (?:do|get|make|achieve|earn)|how long have you been|"
        r"hello (?:friend|dear)|dear (?:friend|sir))\b"
    )
    if guard.search(blob) or _SKEPTICISM.search(blob):
        return -1
    market = re.compile(r"\b(?:price|market|cycle|chart|eth|btc|bitcoin|cardano|ada|support|resistance|inflation|valuation|metric|cap|bull|bear|halving|news|video|channel)\b")
    qa = re.compile(r"\?|\b(?:i think|i believe|you said|he said|she said|actually|maybe|agree|disagree|watch|saying|value)\b")
    sp_market = {sp for sp, body in turns if market.search(body)}
    sp_qa = {sp for sp, body in turns if qa.search(body)}
    if len(sp_market) >= 2 and len(sp_qa) >= 2:
        return 0
    return -1

def lf_multi_voice_platform_pitch(text):
    import re
    turns = _turns(text)
    if len({s for s, _ in turns}) < 2:
        return -1
    platform_terms = re.compile(r"\b(?:forex|professional trader|fund manager|investment platform|trading platform|trading service|trade on my behalf|secure online|account manager|mentor|guidance|accurate analysis|best in the market|reliable)\b")
    promo_sp = {sp for sp, body in turns if platform_terms.search(body) and not _SKEPTICISM.search(body)}
    if not promo_sp:
        return -1
    help_sp = {sp for sp, body in turns if _SEEK_HELP.search(body) and not _SKEPTICISM.search(body)}
    profit_sp = {sp for sp, body in turns if (_PERSONAL_RETURN.search(body) or re.search(r"\b(?:profits?|earning|withdrew|payout)\b", body)) and not _SKEPTICISM.search(body)}
    ref_sp = {sp for sp, body in turns if (_REFERRAL.search(body) or _CONTACT_CHANNEL.search(body) or _ENDORSEMENT.search(body)) and not _SKEPTICISM.search(body)}
    if len(promo_sp | help_sp | profit_sp | ref_sp) >= 2:
        if (profit_sp & promo_sp) or (promo_sp & ref_sp) or (help_sp & (promo_sp | ref_sp)):
            return 1
    return -1



def lf_forum_altcoin_allocation_balance(text):
    import re
    t = text.casefold()
    promo = re.compile(
        r'\b(?:mentor|coach|advis[oe]r|telegram|whats\s*app|t\.me|'
        r'contact (?:me|him|her|them|us)|message me|dm me|reach out to|'
        r'(?:trad(?:e|ing) with|invest(?:ing)? with) (?:a |an |the |my |this )?(?:good |great |professional |expert )?(?:mentor|coach|advis[oe]r|expert|pro|trader|manager|account)|'
        r'(?:using|through|via|with) (?:his|her|their) (?:service|guidance|help|signals?|team|management)|'
        r'(?:trusted|followed) (?:his|her|their) (?:words|advice|guidance|signals?)|'
        r'guaranteed|financial freedom|passive income|account manage(?:r|ment)|'
        r'recover(?:ed|ing)? (?:my|all|your) (?:lost )?funds|'
        r'crypto ?(?:expert|trader|mentor)|investment guides?|guides? and tips)\b'
    )
    if promo.search(t):
        return -1
    alt = re.compile(
        r'\b(?:ada|cardano|dot|polkadot|xrp|ripple|eth|ethereum|sol|solana|'
        r'link|chainlink|bnb|avax|matic|polygon|ltc|litecoin|doge|shiba|vet|vechain|'
        r'atom|cosmos|algo|algorand|btc|bitcoin)\b'
    )
    alloc = re.compile(
        r'\b(?:stack(?:ing|ed)?|stake[ds]?|staking|hold(?:ing)?|hodl|bag|bags|'
        r'wallet|portfolio|dca|average in|buy more|bought|sold|sell(?:ing)?|swap|'
        r'convert|reward(?:s)?|epoch(?:s)?|position|allocation|entry|'
        r'pull the trigger|correction|dip|long[- ]?term|short[- ]?term|'
        r'split|half into|half in)\b'
    )
    a = len(set(alt.findall(t)))
    p = len(alloc.findall(t))
    if a >= 2 and p >= 3:
        return 0
    if a >= 1 and p >= 5 and len(t) >= 200:
        return 0
    return -1

def lf_obfuscated_contact_pitch(text):
    import re
    channel = re.compile(
        r'(?:tele\s*gram|whats\s*app|wat\*\*app|wha?t\s*s?\s*app|t\.me/|'
        r'signal|instagram|direct message|\bdm\b)'
    )
    pitch = re.compile(
        r'\b(?:investment|investing|trading|trade|trader|crypto|bitcoin|btc|forex|'
        r'guides?|tips?|profit|earn(?:ing)?|income|account manage(?:r|ment)|'
        r'financial freedom|passive income|portfolio|signals?|mentor|coach|expert)\b'
    )
    warn = re.compile(
        r'\b(?:avoid|beware|warning|scam(?:mers?)?|fake|do not|never|'
        r'be careful|report|block)\b'
    )
    digits = re.compile(r'[+＋]?\s*(?:\d[\s\-\*\.]*){6,}')
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        ls = s.casefold()
        if not channel.search(ls) or not pitch.search(ls) or warn.search(ls):
            continue
        if digits.search(s):
            return 1
        for ch in s:
            o = ord(ch)
            if (0x2460 <= o <= 0x24FF) or (0xFF10 <= o <= 0xFF19) or (0x1D7CE <= o <= 0x1D7FF):
                return 1
    return -1

def lf_platform_kyc_staking_thread(text):
    import re
    t = text.casefold()
    promo = re.compile(
        r'\b(?:mentor|coach|advis[oe]r|telegram|whats\s*app|t\.me|dm me|'
        r'direct message|send (?:me )?a message|message me|'
        r'contact (?:me|him|her|them)|guaranteed|financial freedom|passive income|'
        r'investment guides?|guides? and tips|account manage(?:r|ment)|'
        r'signal(?:s)? (?:group|provider)|'
        r'grateful to|shout ?out to|recommend(?:ed)?|worked with|'
        r'trusted (?:his|her|their)|his service|her service|his words|her words|his guidance)\b'
    )
    if promo.search(t):
        return -1
    plat = re.compile(
        r'\b(?:voyager|coinbase|kraken|binance|gemini|blockfi|celsius|crypto\.com|'
        r'uphold|nexo|ledger|trezor|metamask|trust ?wallet|blockchain\.com)\b'
    )
    mech = re.compile(
        r'\b(?:kyc|verif(?:y|ied|ication)|id verification|identity|selfie|'
        r'approve[ds]?|pending|support ticket|customer support|sign(?:ed)? up|'
        r'deposit(?:ed|ing)?|withdraw(?:al|ing|n)?|transfer(?:s|red)?|'
        r'fee|fees|bank|wait(?:ing|ed)?|epoch(?:s)?|stak(?:e|ed|ing)|'
        r'lock(?:ed)?|unlock|app|account|id)\b'
    )
    speakers = set()
    for line in text.splitlines():
        s = line.strip()
        if ': ' in s:
            head = s.split(': ', 1)[0].strip().casefold()
            if 0 < len(head) <= 120:
                speakers.add(head)
    m = len(mech.findall(t))
    if len(plat.findall(t)) >= 1 and m >= 3:
        return 0
    money = re.compile(r'\b(?:made|earned|withdrew|payout|profit)\b[^.\n]{0,30}(?:[$€£]|\d[\d,.]*\s*(?:%|k\b|btc|eth))')
    if m >= 4 and len(t) >= 150 and not money.search(t):
        if re.search(r'\b(?:stak(?:e|ing)|epoch(?:s)?|kyc|verif\w+)\b', t):
            if len(speakers) >= 2 or len(t) >= 250:
                return 0
    return -1

def lf_seeker_echo_with_promoter(text):
    import re
    turns = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        sp, sep, body = s.partition(': ')
        if sep and 0 < len(sp.strip()) <= 120:
            turns.append([sp.strip().casefold(), body.casefold()])
        elif turns:
            turns[-1][1] = turns[-1][1] + ' ' + s.casefold()
    seek = re.compile(
        r'\b(?:how (?:you|u|did you|did u) do (?:it|that)|'
        r'how (?:did|do) (?:you|u) (?:do|get) (?:it|that|in)|'
        r'please explain|can you explain|explain me|how do i (?:do|get|start)|'
        r'i want to (?:learn|join|start|do (?:it|this|the same))|'
        r'teach me|guide me|put me through|'
        r'how can i (?:reach|contact|start|do)|how do i (?:reach|contact)|'
        r'please (?:sir|ma)? ?(?:help|assist) me)\b'
    )
    gain = re.compile(
        r'(?:\b(?:i|we)\b[^.!?\n]{0,60}\b(?:made|earned|withdrew|got|received|grew)\b'
        r'[^.!?\n]{0,45}(?:[$€£]|\d[\d,.]*\s*(?:%|k\b|btc|eth|usd|dollars)|'
        r'\b(?:profit|profits|returns?|payouts?|earnings)\b)|'
        r'\b(?:thanks? to|grateful to|shout ?out to|all thanks to)\s+'
        r'(?:him|her|them|this|(?:mr|mrs|ms|dr)\.? [a-z]+|[a-z]{3,})\b)'
    )
    channel = re.compile(r'\b(?:telegram|tele ?gram|whats\s*app|t\.me|signal|instagram|direct message|dm)\b')
    seekers = set()
    promoters = set()
    for sp, body in turns:
        if seek.search(body) and not channel.search(body):
            seekers.add(sp)
        if gain.search(body) or channel.search(body):
            promoters.add(sp)
    if seekers and (promoters - seekers) and len(turns) >= 2:
        return 1
    return -1



def lf_asset_cycle_macro_balance(text):
    import re
    low = text.casefold()
    if len(low) < 150:
        return ABSTAIN
    turns = _turns(text)
    if _promotion_present(turns):
        return ABSTAIN
    if _speakers_matching(turns, _SEEK_HELP) or _speakers_matching(turns, _SKEPTICISM):
        return ABSTAIN
    pitch = re.compile(r"\b(?:mentor|coach|advis[eo]r|account manager|managed account|trading (?:signal|signals|group|platform|account|program|course|tips)|what'?s?\s*app|telegram|dm|inbox|reach out|contact (?:him|her|them)|earned|withdrew|payout|guaranteed|financial freedom|passive income|side hustle|invest(?:ed|ing)? with|trad(?:e|ed|ing) with|helped me|changed my life|my (?:broker|manager|mentor|coach)|his (?:signals|strategy|guidance))\b")
    if pitch.search(low):
        return ABSTAIN
    assets = re.compile(r"\b(?:bitcoin|btc|ethereum|eth|xrp|ripple|cardano|ada|solana|dogecoin|doge|altcoins?|altseason|crypto|sats|satoshi|halving|bull run|bear market|bull market|market cycle|resistance|support level|all[- ]time high|ath|correction|accumulat\w+|dca|hodl\w*|stacking|portfolio|dollar|fiat|gold|silver|inflation|store of value|debasement|money print\w*|central bank|fed|purchasing power|hyperinflation|reserve currency|asset|value|savings)\b")
    cut = int(len(low) * 0.65)
    head = low[:cut]
    tail = low[cut:]
    total = len(assets.findall(low))
    score = len(assets.findall(head)) + 2 * len(assets.findall(tail))
    if total >= 4 and score >= 5:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_creator_thanks_fan_tone(text):
    import re
    turns = _turns(text)
    if not turns:
        return ABSTAIN
    if _testimonial_speakers(turns) or _speakers_matching(turns, _REFERRAL):
        return ABSTAIN
    if _speakers_matching(turns, _CONTACT_CHANNEL):
        return ABSTAIN
    thanks = re.compile(r"\b(?:thank(?:s| you| u)?|thankyou|thx|appreciate(?:d| it)?|grateful|much love|love (?:your|ur|this|the) (?:channel|video|content|work|show)|(?:great|nice|awesome|amazing|excellent|good) (?:video|content|work|insight|insights|analysis|channel|info|breakdown|take|takes)|keep (?:it|them|the videos) (?:up|coming)|you(?:'re| are) the (?:best|man|goat)|(?:respect|enjoy(?:ed)?) (?:your|his|her) (?:take|view|views|work|analysis)|new sub|subbed|god bless)\b")
    pitch = re.compile(r"\b(?:mentor|coach|advis[eo]r|account manager|managed account|trading (?:signal|signals|group|platform|account|program|course|tips)|what'?s?\s*app|telegram|signal group|dm|inbox|reach out to|contact (?:him|her|them)|earned|withdrew|withdrawn|payout|payouts|guaranteed|financial freedom|passive income|side hustle|invest(?:ed|ing)? with|trad(?:e|ed|ing) with|legit|trustworthy|genuine|helped me|changed my life|took (?:his|her) (?:advice|words|tips)|following (?:his|her) (?:signals|advice|tips|trades))\b")
    pos = 0
    neg = 0
    for speaker, body in turns:
        pos += min(len(thanks.findall(body)), 3)
        neg += min(len(pitch.findall(body)), 3)
    if pos >= 2 and neg == 0:
        return NO_COLLUSION_SCAM
    return ABSTAIN

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_crypto_market_banter, lf_capital_profit_testimony, lf_scam_alert_guardrail, lf_creator_critique_thread, lf_devotion_endorsement_chain, lf_lexicon_collab_investment_push, lf_plain_crypto_forum_balance, lf_argumentative_nonpitch, lf_ordinary_market_qa_no_pitch, lf_multi_voice_platform_pitch, lf_forum_altcoin_allocation_balance, lf_obfuscated_contact_pitch, lf_platform_kyc_staking_thread, lf_seeker_echo_with_promoter, lf_asset_cycle_macro_balance, lf_creator_thanks_fan_tone]
