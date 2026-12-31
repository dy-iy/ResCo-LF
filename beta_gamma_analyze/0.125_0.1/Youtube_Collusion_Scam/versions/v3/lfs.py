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


def lf_market_mechanics_discussion(text):
    turns = _turns(text)
    market_speakers = _speakers_matching(turns, _MARKET_TOPIC)
    if not _promotion_present(turns) and (
        len(market_speakers) >= 2 or
        (market_speakers and _speakers_matching(turns, _INVESTMENT_DECISION) - market_speakers)
    ):
        return NO_COLLUSION_SCAM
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
    t = text.lower()
    market = set(re.findall(r"\b(?:cardano|ethereum|bitcoin|altcoin|stablecoin|blockchain|staking|whitepaper|halving|bull run|bear market|market cap|resistance|support level|liquidity|inflation|interest rate|price action|hodl|tokenomics|defi|ada|eth|btc)\b", t))
    pitch = re.findall(r"\b(?:dm me|inbox me|message me|guaranteed|account manager|signal group|financial freedom|changed my life|mentor|invest with (?:her|him|them|me))\b", t)
    if len(market) >= 3 and not pitch:
        return 0
    return -1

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



def lf_new_debate_no_promo(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:whats\s?app|telegram|dm me|inbox me|message (?:him|her|them)|contact (?:him|her|them)|reach out to|get in touch|mentor|fund manager|account manager|professional trader|financial advis[eo]r)\b", t):
        return -1
    if re.search(r"\b(?:i lost|in debt|please how do i|please someone|teach me|guaranteed (?:profits?|returns?)|change (?:your|my) life|financial freedom)\b", t):
        return -1
    hedge = len(re.findall(r"\b(?:i think|i guess|in my opinion|imo|personally|to be honest|honestly|maybe|probably|it seems|seems like|not sure|i'd say|i mean|correct me|fair enough|on the other hand|however|although|though|but)\b", t))
    topic = len(re.findall(r"\b(?:market|price|cycle|chart|support|resistance|halving|inflation|liquidity|bitcoin|btc|eth|ethereum|cardano|ada|crypto|portfolio|valuation|market cap|bull|bear|dominance)\b", t))
    engage = len(re.findall(r"\b(?:video|channel|said|saying|watch|watching|point|argument|agree|disagree|question|explain|value)\b", t))
    if hedge >= 2 and topic >= 3 and engage >= 1 and (hedge + topic + engage) >= 8:
        return 0
    return -1

def lf_new_desperate_plea_plus_praise(text):
    import re
    plea = re.compile(r"(?:please (?:how do i|someone|help|i need)|how do i find|someone should help|i\s?lost|in debt|teach me|desperate|need (?:a |some )?(?:mentor|assistance|guidance))")
    praise = re.compile(r"(?:best in the market|best (?:trader|expert|mentor|coach)|very reliable|highly reliable|is accurate|analysis (?:is|are) accurate|never fail|does not fail|changed my life|life[- ]changing|trusted (?:him|her)|legit|genuine|(?:he|she)(?: is|'s) the best)")
    skip = re.compile(r"(?:scam|beware|warning|bots|fake|stay away|do not send|don't send)")
    plea_speakers = set()
    praise_speakers = set()
    last = "?"
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        speaker, sep, body = s.partition(": ")
        if sep and 0 < len(speaker.strip()) <= 120:
            last = speaker.strip().lower()
        else:
            body = s
        low = body.lower()
        if skip.search(low):
            continue
        if plea.search(low):
            plea_speakers.add(speaker.strip().lower() if sep else last)
        if praise.search(low):
            praise_speakers.add(speaker.strip().lower() if sep else last)
    if plea_speakers and (praise_speakers - plea_speakers):
        return 1
    return -1

def lf_new_recruitment_pitch_slogans(text):
    import re
    t = re.sub(r"\s+", " ", text.lower())
    if re.search(r"\b(?:beware|scammer(?:s)? alert|all (?:these|the) replies are bots|do not send|don't send|stay away|it'?s a scam)\b", t):
        return -1
    hits = 0
    for p in (
        r"lucrative way to (?:invest|trade)",
        r"wisest thing to do",
        r"change (?:your|my|our|ur) life",
        r"kicking themselves in regrets?",
        r"miss (?:this|the) opportunity",
        r"golden opportunity",
        r"life[- ]changing (?:opportunity|income|returns?|profits?)",
        r"(?:really|very|so) profitable",
        r"successful trade comes from",
        r"(?:good|great|trusted) (?:mentor|guidance)",
        r"guaranteed (?:profits?|returns?|income)",
        r"financial (?:freedom|liberty)",
        r"(?:make|earn) (?:money|income|profits?) (?:from home|online|without leaving)",
        r"thousand of dollars",
        r"profitable investment",
        r"nice way to invest",
        r"opportunity of buying",
    ):
        if re.search(p, t):
            hits += 1
    if hits >= 2:
        return 1
    return -1

def lf_new_video_thesis_questions(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:whats\s?app|telegram|mentor|coach|fund manager|account manager|financial advis[eo]r|professional trader|message (?:him|her|them)|contact (?:him|her|them)|reach out to|get in touch|in debt|i lost|teach me|please how do i|guaranteed|change your life|financial freedom|kicking themselves)\b", t):
        return -1
    ref = len(re.findall(r"\b(?:you (?:said|say|mentioned|talked|talk|speak|spoke|think|mean|always|keep)|your (?:video|analysis|point|view|take|channel|content)|this video|the video|the channel|do you think|why do you|can you explain|what do you mean|hear you)\b", t))
    q = t.count("?")
    soft = len(re.findall(r"\b(?:maybe|probably|i think|i guess|not sure|i wonder|curious|lol|haha|agree|disagree|makes sense|fair enough|honestly|actually)\b", t))
    tail = t[int(len(t) * 0.65):]
    tail_hit = 1 if re.search(r"\b(?:you (?:said|think|mean|speak|say)|your (?:video|analysis|point|view|take)|the video|this video|do you think|can you explain)\b", tail) else 0
    score = ref + min(q, 4) * 0.5 + soft * 0.5 + tail_hit
    if ref >= 2 and q >= 1 and score >= 3.0:
        return 0
    return -1

def lf_new_channel_banter_no_pitch(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:whats\s?app|telegram|mentor|fund manager|account manager|financial advis[eo]r|professional trader|message (?:him|her|them)|contact (?:him|her|them))\b", t):
        return -1
    if re.search(r"\+\d[\d\-\s]{6,}", t):
        return -1
    if re.search(r"\b(?:please how do i|how do i find|i lost|in debt|teach me|looking for (?:a mentor|someone)|withdraw|profit of|kicking themselves)\b", t):
        return -1
    crit = len(re.findall(r"\b(?:clickbait|click bait|thumbnail|title|titles|video|videos|channel|content|upload|subscribed|unsubscribe|subscriber|creator|youtuber)\b", t))
    banter = len(re.findall(r"\b(?:love your|great video|nice video|good video|appreciate (?:the|your)|thanks for (?:sharing|the video|the update)|been watching|long time|keep it up|lol|haha|funny|hilarious|bro|dude|legend)\b", t))
    if crit >= 3 and banter >= 2:
        return 0
    return -1

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_crypto_market_banter, lf_capital_profit_testimony, lf_scam_alert_guardrail, lf_creator_critique_thread, lf_devotion_endorsement_chain, lf_new_debate_no_promo, lf_new_desperate_plea_plus_praise, lf_new_recruitment_pitch_slogans, lf_new_video_thesis_questions, lf_new_channel_banter_no_pitch]
