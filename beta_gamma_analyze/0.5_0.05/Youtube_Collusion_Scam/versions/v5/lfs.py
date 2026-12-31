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
    turns = _turns(text)
    market = set(re.findall(r"\b(?:cardano|ethereum|bitcoin|altcoin|stablecoin|blockchain|staking|whitepaper|halving|bull run|bear market|market cap|resistance|support level|liquidity|inflation|interest rate|price action|hodl|tokenomics|defi|ada|eth|btc)\b", t))
    pitch = re.findall(r"\b(?:dm me|inbox me|message me|guaranteed|account manager|signal group|financial freedom|changed my life|mentor|invest with (?:her|him|them|me))\b", t)
    extra = re.compile(
        r"\b(?:telegram|whats\s?app|signal app|introduce you to|asset management|"
        r"(?:his|her|their) (?:service|services|advice|words|guidance|program|platform|team)|"
        r"trusted (?:his|her|their)|indebted to|changed my (?:entire |whole )?life|"
        r"(?:trade on (?:my|our) behalf|on my behalf)|"
        r"(?:certified|professional|expert|trusted) (?:broker|trader|manager)|"
        r"made (?:over )?[$\u20ac\u00a3] ?\d|earned (?:over )?[$\u20ac\u00a3] ?\d|"
        r"withdr(?:aw(?:al|n|ing)?|ew))\b"
    )
    if (len(market) >= 3 and not pitch and not extra.search(t)
            and not _promotion_present(turns)):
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



def lf_peer_disagreement_market_thread(text):
    import re
    turns = _turns(text)
    if len(turns) < 3:
        return -1
    if len({s for s, b in turns}) < 2:
        return -1
    lower = text.casefold()
    if _promotion_present(turns):
        return -1
    if _ENDORSEMENT.search(lower) or _REFERRAL.search(lower) or _CONTACT_CHANNEL.search(lower):
        return -1
    pitch = re.compile(r"\b(?:profit(?:able|s)?|earning|earn(?:ed|ing)?|returns?|payout|withdraw(?:al|n)?|invest(?:ed|ing|ment)?|digital currency|forex|signal|account manager|private (?:group|platform)|change[d]? (?:my |your )?life)\b")
    ask = re.compile(r"\b(?:how (?:do|can|did|you)|can you (?:explain|teach|show|guide)|explain me|guide me|teach me|dm|inbox|message me|text me|whats\s*app|telegram)\b|@[a-z0-9_.-]{2,}")
    pitch_speakers = _speakers_matching(turns, pitch)
    if len(pitch_speakers) >= 2:
        return -1
    if ask.search(lower) and re.search(r"@[a-z0-9_.-]{2,}", lower):
        return -1
    invest = re.compile(r"\b(?:invest(?:ed|ing|ment)?|bu(?:y|ying)|sell(?:ing)?|portfolio)\b")
    platform = re.compile(r"\b(?:exchange|broker|wallet|platform|robinhood|binance|coinbase)\b")
    invest_speakers = _speakers_matching(turns, invest)
    platform_speakers = _speakers_matching(turns, platform)
    if invest_speakers and platform_speakers and (invest_speakers - platform_speakers or platform_speakers - invest_speakers):
        return -1
    promo = re.compile(r"\b(?:whats\s*app|telegram|inbox me|dm me|mentor|coach|advis[eo]r|signal group|guaranteed|invest with|link in bio|join my|private platform)\b")
    hedge = re.compile(r"\b(?:i think|i feel|maybe|probably|honestly|imo|in my opinion|not sure|i mean|actually|kind of|sort of|personally|to be fair|fair enough|lol|lmao|haha|i guess)\b")
    topic = re.compile(r"\b(?:bitcoin|btc|eth|ethereum|ada|cardano|solana|crypto|market|price|cycle|bull|bear|altcoins?|nfts?|mining|halving|portfolio|inflation|dollar)\b")
    disc = re.compile(r"\b(?:you(?:'re| are) wrong|you(?:'re| are) right|i disagree|i agree|makes sense|good point|no way|come on|i doubt|we will see|we'll see|time will tell|that's fair|that's not true)\b")
    if not topic.search(lower):
        return -1
    score = 0.0
    n_total = len(turns)
    for i, (sp, body) in enumerate(turns):
        if promo.search(body):
            return -1
        w = 2.0 if i >= int(n_total * 0.65) else 1.0
        score += w * (2.0 * len(hedge.findall(body)) + 1.5 * len(disc.findall(body)) + 0.6 * len(topic.findall(body)))
    if score >= 9.0:
        return NO_COLLUSION_SCAM
    return -1

def lf_lure_phrase_multi_speaker(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    lure = re.compile(r"\b(?:profitable|lucrative|life[- ]chang\w*|change your life|financial freedom|guarantee\w*|regrets?|wisest thing|best in the market|accurate (?:analys[ie]s|prediction)|very reliable|trusted|consistent profit\w*|professional (?:trader|trading|expert)|trade with a professional|expert (?:trader|advice)|passive income|wise (?:way|thing|decision)|easy money|(?:good|great|right) mentor)\b")
    trading = re.compile(r"\b(?:forex|trading|trade|trader|bitcoin|crypto(?:currency)?|invest(?:ment|ing|ed)?|stocks?|portfolio|account manager)\b")
    lower = text.casefold()
    if not trading.search(lower):
        return -1
    total = 0
    spk = {}
    for s, b in turns:
        if _SKEPTICISM.search(b):
            continue
        n = len(lure.findall(b))
        if n:
            total += n
            spk[s] = spk.get(s, 0) + n
    if total < 2 or len(spk) < 2:
        return -1
    return COLLUSION_SCAM

def lf_clickbait_channel_critique(text):
    import re
    turns = _turns(text)
    if len(turns) < 2 or _promotion_present(turns):
        return -1
    crit = re.compile(r"\b(?:click\s?bait(?:y|ing)?|unsubscrib\w*|unsub\b|thumbnail|scary titles?|crazy titles?|misleading|baiting|i'?m out\b|i am out\b|buh+ ?bye|not watching (?:this|anymore)|stop watching|your (?:titles?|videos?|content) (?:are|is)\b|don'?t watch)\b")
    topic = re.compile(r"\b(?:crypto|bitcoin|btc|eth|ada|cardano|market|price|channel|video|youtube|subscri\w*|assets?|digital)\b")
    lower = text.casefold()
    if not topic.search(lower):
        return -1
    hits = 0
    spk = set()
    for s, b in turns:
        n = len(crit.findall(b))
        if n:
            hits += n
            spk.add(s)
    if hits < 1 or not spk:
        return -1
    if _PERSONAL_RETURN.search(lower) and _ADVISER.search(lower):
        return -1
    return NO_COLLUSION_SCAM

def lf_holder_cycle_banter(text):
    import re
    turns = _turns(text)
    if len(turns) < 2 or _promotion_present(turns):
        return -1
    lower = text.casefold()
    promote = re.compile(r"\b(?:whats\s*app|telegram|mentor|coach|professional (?:trader|trading|expert)|guarantee\w*|inbox|dm me|financial freedom|life[- ]chang\w*|withdraw\w*|payout\w*|profits? of|recommend(?:ed)? (?:him|her|them))\b")
    if promote.search(lower):
        return -1
    asset = re.compile(r"\b(?:cardano|ada|ethereum|eth|bitcoin|btc|solana|polkadot|altcoins?|nfts?|helium|mining)\b")
    cycle = re.compile(r"\b(?:market cycle|cycle|bull run|bear market|accumulat\w*|dca|bags?|bagholder|holding|support|resistance|price (?:action|target)|all[- ]time high|ath|market cap|valuation|regression|correction)\b")
    hedge = re.compile(r"\b(?:maybe|probably|pretty (?:much|good|sure)|i think|i guess|not sure|we'll see|could be|lol|lmao|haha|doubt|honestly|kinda|sort of|might)\b")
    n_asset = len(asset.findall(lower))
    n_cycle = len(cycle.findall(lower))
    n_hedge = len(hedge.findall(lower))
    if n_asset >= 1 and n_cycle >= 2 and n_hedge >= 2 and (n_asset + n_cycle) >= 4:
        return NO_COLLUSION_SCAM
    return -1



def lf_lb_asset_tech_debate(text):
    import re
    turns = _turns(text)
    if len({t[0] for t in turns}) < 2:
        return ABSTAIN
    asset = re.compile(r"\b(?:cardano|ada|ethereum|eth|xrp|ripple|bitcoin|btc|solana|altcoins?|defi|smart contracts?|gas fees?|staking|ecosystem|roadmap|scalabilit\w*|layer 2|tokenomics|network upgrade)\b")
    hedge = re.compile(r"\b(?:i think|imo|in my opinion|maybe|probably|not sure|i doubt|seems?|it depends|i don't think|honestly|personally|my take|to be fair)\b")
    asset_score = 0
    hedge_hits = 0
    asset_speakers = set()
    for speaker, body in turns:
        if _ENDORSEMENT.search(body) or _REFERRAL.search(body) or _PERSONAL_RETURN.search(body) or _ADVISER.search(body):
            return ABSTAIN
        a = len(asset.findall(body))
        if a:
            asset_score += min(a, 3)
            asset_speakers.add(speaker)
        hedge_hits += min(len(hedge.findall(body)), 2)
    if asset_score >= 3 and hedge_hits >= 1 and len(asset_speakers) >= 2:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_struct_exchange_onboarding(text):
    import re
    turns = _turns(text)
    if len({t[0] for t in turns}) < 2:
        return ABSTAIN
    exch = re.compile(r"\b(?:kraken|coinbase|binance|voyager|gemini|ftx|bitstamp|crypto\.com|blockfi|exchange|wait ?list|kyc|verify|verified|deposit|withdraw\w*|transfer|buy (?:some )?(?:ada|cardano|btc|bitcoin|eth|crypto)|where (?:can|do) i buy|which exchange|not (?:available|supported) in)\b")
    bad = re.compile(r"\b(?:referral link|ref link|affiliate|promo code|whats\s*app|telegram|direct message|mentor|financial advis[eo]r|investment coach)\b")
    hits = 0
    speakers = set()
    for speaker, body in turns:
        if _ENDORSEMENT.search(body) or _REFERRAL.search(body) or _PERSONAL_RETURN.search(body) or _ADVISER.search(body) or bad.search(body):
            return ABSTAIN
        m = len(exch.findall(body))
        if m:
            hits += min(m, 3)
            speakers.add(speaker)
    if hits >= 3 and len(speakers) >= 2:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_lb_loss_peer_empathy(text):
    import re
    turns = _turns(text)
    if len({t[0] for t in turns}) < 2:
        return ABSTAIN
    loss = re.compile(r"\b(?:panic\w*|in the red|in red|bag ?holders?|down bad|underwater|hodl\w*|bear market|crash\w*|drawdown|los(?:t|ing|es)|red everywhere|overtrad\w*|blew (?:my |up )?(?:account|it)|blown (?:my |up )?account|getting burn|dip)\b")
    peer = re.compile(r"\b(?:(?:just )?(?:don't|do not|never) sell|stop trading|why (?:are|were) you|don't be (?:a )?(?:degenerate )?gambler|only (?:invest|put in) what|patience|wait (?:it out|and see|for)|hold (?:it|on|tight|through)|dca|buy the dip|you only lose (?:if|when) you sell|paper hands|time in (?:the )?market|not financial advice|long[- ]term|zoom out|it takes time)\b")
    endorse_any = False
    loss_score = 0
    peer_score = 0
    peer_speakers = set()
    for speaker, body in turns:
        if _ENDORSEMENT.search(body) or _PERSONAL_RETURN.search(body) or _REFERRAL.search(body) or _ADVISER.search(body):
            endorse_any = True
            continue
        l = len(loss.findall(body))
        p = len(peer.findall(body))
        if l:
            loss_score += min(l, 2)
        if p:
            peer_score += min(p, 2)
            peer_speakers.add(speaker)
    if endorse_any:
        return ABSTAIN
    if loss_score >= 2 and peer_score >= 2 and len(peer_speakers) >= 2:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_struct_dm_help_invitation(text):
    import re
    turns = _turns(text)
    if len({t[0] for t in turns}) < 2:
        return ABSTAIN
    dm = re.compile(r"\b(?:(?:dm|inbox|message|text|pm)\s+me\b|send (?:me )?(?:a )?(?:dm|message|text|direct message)|contact me\b|reach out to me\b|(?:dm|inbox|message) for (?:more|details|info|guidance|help|tips)|i (?:can )?(?:teach|guide|mentor) you|let me (?:guide|help) you|i (?:can )?help you (?:trade|invest|recover))")
    seek = re.compile(r"\b(?:(?:need|looking for) (?:some(?:one|body)|help|a (?:mentor|coach|guide|expert))|(?:how|where) (?:can|do) i (?:start|invest|trade|begin|contact)|tired of (?:trading|losses)|blew my|blown my|keep losing|getting burn|want(?:ing)? (?:to )?(?:learn|start|invest|trade))\b")
    witness = re.compile(r"(?:\bi (?:made|earned|withdrew|received|grew)\b|using (?:his|her|their) (?:service|guidance|advice|strategy|help|signals)|(?:his|her|their) (?:service|guidance|advice|words|signals)|\bgave me (?:profits?|returns?)|profits? of (?:over|about)\b)")
    dm_speakers = set()
    seek_hits = 0
    witness_speakers = set()
    for speaker, body in turns:
        if dm.search(body):
            dm_speakers.add(speaker)
        if seek.search(body):
            seek_hits += 1
        if witness.search(body) and not _SKEPTICISM.search(body):
            witness_speakers.add(speaker)
    if dm_speakers and (seek_hits >= 1 or witness_speakers):
        return COLLUSION_SCAM
    return ABSTAIN



def lf_struct_derision_debate_no_pitch(text):
    import re
    turns = _turns(text)
    if len(turns) < 3:
        return ABSTAIN
    deride = re.compile(
        r"\b(?:you (?:really )?do(?:n'?t| not) know|what are you talking about|"
        r"aged well|parroting|you are wrong|you'?re wrong|wrong\b|"
        r"lol|lmao|haha|ridiculous|nonsense|not impressed|"
        r"less and less impressed|overrated|shill(?:ing)?|"
        r"proof of (?:stake|work)|i disagree|get a clue|clueless|"
        r"stop (?:watching|following))\b"
    )
    pitch = re.compile(
        r"\b(?:whats\s*app|wat\*?\*?app|telegram|t\.me/|"
        r"contact (?:him|her|them|me|us)|message (?:him|her|them)|"
        r"text (?:him|her|me)|referred|helped me|profits? of|made over|"
        r"per month|per week|investment (?:guides?|tips?|plans?|platform)|"
        r"asset management|account manager|fund manager)\b"
    )
    if pitch.search(text):
        return ABSTAIN
    if _testimonial_speakers(turns) or _speakers_matching(turns, _REFERRAL):
        return ABSTAIN
    if _speakers_matching(turns, _CONTACT_CHANNEL):
        return ABSTAIN
    deriders = {s for s, b in turns if deride.search(b)}
    reply_turns = sum(1 for s, b in turns if "@" in b)
    if len(deriders) >= 2:
        return NO_COLLUSION_SCAM
    if len(deriders) == 1 and reply_turns >= 2 and len({s for s, _ in turns}) >= 3:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_lb_staking_wallet_mechanics(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    tech = re.compile(
        r"\b(?:stak(?:e|ed|ing)|delegat(?:e|ed|ing)|epoch|wallet|address|ledger|"
        r"withdraw(?:al)?|sync(?:ing)?|validator|node|gas fee|smart contract|"
        r"proof of stake|cardano|ada|xrp|reward(?:s)?|transfer)\b"
    )
    tech_speakers = {s for s, b in turns if tech.search(b)}
    if len(tech_speakers) < 2:
        return ABSTAIN
    if _testimonial_speakers(turns):
        return ABSTAIN
    if _speakers_matching(turns, _REFERRAL):
        return ABSTAIN
    if _speakers_matching(turns, _PERSONAL_RETURN):
        return ABSTAIN
    earn = re.compile(r"\b(?:profit|payout|earned|withdrew|per month|per week|investment (?:guides?|tips?|plans?))\b")
    for speaker, body in turns:
        if _CONTACT_CHANNEL.search(body) and (earn.search(body) or len(speaker) > 25):
            return ABSTAIN
    return NO_COLLUSION_SCAM

def lf_lb_recovery_referral_chain(text):
    import re
    turns = _turns(text)
    if not turns:
        return ABSTAIN
    testi = re.compile(
        r"\b(?:helped me (?:get back|recover|earn)|got back (?:all )?my lost|"
        r"recovered my (?:lost )?funds?|never thought this was real|"
        r"until i met|made everything easy|average lifestyle|"
        r"my (?:first|last) investment with (?:her|him|them)|"
        r"profits? of over|financial (?:struggle|freedom)|"
        r"never fails|does not fail)\b"
    )
    refer = re.compile(
        r"\b(?:(?:tell|inform|let) (?:him|her|them) (?:that )?i (?:referred|sent|gave)|"
        r"referred (?:you|me|him|her)|was referred|were referred|"
        r"use my name|mention (?:my name|that i)|"
        r"when you (?:contact|message|dm|text) (?:him|her|them))\b"
    )
    up = "\U0001f446"
    up2 = "\u261d"
    t_speakers = {s for s, b in turns if testi.search(b)}
    r_speakers = {s for s, b in turns if refer.search(b) or up in b or up2 in b}
    chain = bool(refer.search(text)) or up in text or up2 in text
    if chain and len(t_speakers | r_speakers) >= 2:
        return COLLUSION_SCAM
    if len(t_speakers) >= 2 and len({s for s, _ in turns}) >= 2:
        return COLLUSION_SCAM
    return ABSTAIN

def lf_struct_obfuscated_digits_contact(text):
    import re
    turns = _turns(text)
    if not turns:
        return ABSTAIN
    obf = re.compile(r"[\u2460-\u24ff\u3251-\u325f\U0001d7ce-\U0001d7ff\uff10-\uff19]")
    spam_name = re.compile(r"\b(?:tele|telegram|whats\s*app|wat\*?\*?app|signal|t\.me|contact|helpline|plus|call)\b")
    endorse_like = re.compile(r"\b(?:thanks? to|helped me|made everything|made me (?:a lot|so)|never thought|real until|i met|get back|recovered|my lost|referred|cashed out|withdrew|payout)\b")
    spam_speakers = set()
    for speaker, body in turns:
        name_hit = bool(obf.search(speaker)) or (len(speaker) > 28 and bool(spam_name.search(speaker)))
        body_hit = bool(obf.search(body)) and bool(re.search(r"\d{6,}", body))
        if name_hit or body_hit:
            spam_speakers.add(speaker)
    if len(spam_speakers) >= 2:
        return COLLUSION_SCAM
    if len(spam_speakers) == 1 and endorse_like.search(text):
        return COLLUSION_SCAM
    return ABSTAIN

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_crypto_market_banter, lf_capital_profit_testimony, lf_scam_alert_guardrail, lf_creator_critique_thread, lf_devotion_endorsement_chain, lf_peer_disagreement_market_thread, lf_lure_phrase_multi_speaker, lf_clickbait_channel_critique, lf_holder_cycle_banter, lf_lb_asset_tech_debate, lf_struct_exchange_onboarding, lf_lb_loss_peer_empathy, lf_struct_dm_help_invitation, lf_struct_derision_debate_no_pitch, lf_lb_staking_wallet_mechanics, lf_lb_recovery_referral_chain, lf_struct_obfuscated_digits_contact]
