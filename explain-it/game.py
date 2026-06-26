#!/usr/bin/env python3
"""Explain It — daily articulation, pitch, and management communication practice."""

import json
import os
import re
import sys
import random
import textwrap
from datetime import date
from pathlib import Path

# ── Content ───────────────────────────────────────────────────────────────────

CONCEPTS = [
    "compound interest", "natural selection", "the placebo effect",
    "how a vaccine works", "what inflation is", "supply and demand",
    "the Dunning-Kruger effect", "machine learning", "cryptocurrency",
    "what a black hole is", "cognitive dissonance", "confirmation bias",
    "the butterfly effect", "opportunity cost", "the sunk cost fallacy",
    "what DNA does", "how the internet works", "why the sky is blue",
    "what entropy means", "the prisoner's dilemma", "what a recession is",
    "photosynthesis", "the social contract", "what a firewall does",
    "why we dream", "what an algorithm is", "how voting works",
    "what empathy means", "the Overton window", "what a monopoly is",
    "how antibiotics work", "the greenhouse effect", "impostor syndrome",
    "what sovereignty means", "how a search engine works",
    "what a paradigm shift is", "the concept of consent",
    "what feedback loops are", "how habits form", "the bystander effect",
    "what recursion is", "how the stock market works", "what peer review is",
    "the concept of infinity", "how cancer develops", "what a subsidy does",
    "how encryption works", "what a logical fallacy is", "how tides work",
    "what trauma does to the brain", "what a carbon footprint is",
    "how compilers work", "what systemic racism means", "how loans work",
    "what a constitution does", "the concept of privilege", "how memory works",
    "what a paradigm is", "why sleep matters", "what peer pressure is",
    "what a trade deficit is", "how the immune system works",
    "what net neutrality is", "the concept of sunk cost", "what irony is",
    "how propaganda works", "what a social norm is", "how taxes work",
    "what burnout is", "the concept of risk", "what a hypothesis is",
    "how negotiation works", "what critical thinking is",
]

AUDIENCES = [
    ("a curious 8-year-old",
     "Use simple words, short sentences, and a fun analogy."),
    ("your grandparent who has never owned a smartphone",
     "Everyday analogies only. Zero jargon."),
    ("a new employee on their first day",
     "Clear and welcoming. Assume zero context."),
    ("a skeptical journalist",
     "Be factual and precise. Anticipate follow-up questions."),
    ("a busy CEO with 30 seconds",
     "One or two sentences. Core idea only."),
    ("a friend who asks 'but why should I care?'",
     "Make it personally relevant to their daily life."),
    ("someone from 200 years ago",
     "No modern references. Pure first principles."),
    ("a high schooler who thinks they already know everything",
     "Be engaging. Include something surprising."),
    ("a non-native English speaker learning the language",
     "Short words, short sentences, no idioms."),
    ("a scientist from a completely different field",
     "You can be precise, but don't assume shared vocabulary."),
]

# Pitch scenarios: (subject, listener, context)
PITCH_SCENARIOS = [
    ("a habit-tracking app for people who've tried and failed before",
     "a Series A investor", "You have 60 seconds in an elevator."),
    ("yourself as a freelancer",
     "a potential client you just met at a conference", "They asked 'so what do you do?'"),
    ("a four-day work week policy",
     "your skeptical manager", "You have one minute before a meeting starts."),
    ("a community garden in your neighbourhood",
     "your local city councillor", "You bumped into them at a café."),
    ("a mentorship programme at your company",
     "the Head of HR", "You're pitching it cold over email — subject line included."),
    ("a podcast about everyday philosophy",
     "a potential co-host you admire", "You're asking them to join."),
    ("a tool that summarises long email threads",
     "a product manager at a mid-size tech company", "They're evaluating new tools."),
    ("yourself for a promotion",
     "your manager's manager", "You have 90 seconds in a skip-level."),
    ("a documentary idea about street food vendors",
     "a streaming platform commissioning editor", "You have a 2-minute pitch slot."),
    ("a carbon-offset marketplace for small businesses",
     "an angel investor focused on climate tech", "Demo day lightning round."),
    ("a mental health day policy for schools",
     "a school board committee", "You're the last presenter in a long evening."),
    ("a new feature your team built",
     "the company's all-hands meeting", "90 seconds on stage, mixed technical audience."),
    ("a book you're writing",
     "a literary agent", "You have one paragraph in a query letter."),
    ("yourself as a speaker",
     "a conference organiser", "They asked for a 3-sentence bio."),
    ("a local repair café (fix broken things instead of binning them)",
     "a potential volunteer", "You're tabling at a community fair."),
    ("a subscription box for learning a new skill each month",
     "a retail buyer at a large chain", "They have 2 minutes between meetings."),
    ("a peer tutoring network at a university",
     "the Dean of Students", "You're proposing it for funding."),
    ("an AI tool that drafts meeting agendas",
     "a remote team of 10", "You're demoing it on a Friday standup."),
    ("a personal finance course for recent graduates",
     "a university careers centre manager", "They're deciding whether to host it."),
    ("yourself switching careers into UX design",
     "a hiring manager at a design agency", "Cover letter, first paragraph."),
]

# ── Storage ───────────────────────────────────────────────────────────────────

DATA_FILE = Path.home() / ".explain-it" / "history.json"


def load_history() -> dict:
    if not DATA_FILE.exists():
        return {}
    with open(DATA_FILE) as f:
        return json.load(f)


def save_history(history: dict):
    DATA_FILE.parent.mkdir(exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(history, f, indent=2)


# ── Streak ────────────────────────────────────────────────────────────────────

def get_streak(history: dict, key: str) -> int:
    streak = 0
    d = date.today()
    while True:
        rec = history.get(str(d), {})
        if rec.get(key):
            streak += 1
            d = date.fromordinal(d.toordinal() - 1)
        else:
            break
    return streak


# ── Work mode content (Triumph / mechatronics / management track) ─────────────

WORK_CONCEPTS = [
    # Technical — explain to a non-engineer
    "what a semi-active suspension system does",
    "why ECU calibration affects ride quality",
    "what a CAN bus is and why it matters",
    "how an inertial measurement unit works",
    "what FMEA is and why engineers do it",
    "the difference between hardware-in-the-loop and real vehicle testing",
    "what a design freeze means and why it exists",
    "how a supplier PPAP works",
    "what electromagnetic compatibility (EMC) testing is",
    "why software validation takes so long",
    "what a duty cycle is for an actuator",
    "the difference between a prototype and a production part",
    "what a technical risk register is",
    "how change control works in a vehicle programme",
    "what a design review is for",
    "why wire harness routing matters for reliability",
    "what a fault mode is and how it's managed",
    "the difference between verification and validation",
    "what a system requirement is versus a component requirement",
    "how a stage gate process controls a vehicle programme",
    "what functional safety (ISO 26262) means in practice",
    "why mass production tooling differs from prototype tooling",
    "what a lessons learned review is for",
    "how ride height sensors affect suspension behaviour",
    "what over-the-air updates mean for vehicle ECUs",
]

# Work scenarios: (situation, audience, context)
# Structure: what do you need to communicate and to whom?
WORK_SCENARIOS = [
    (
        "a supplier has missed a key milestone and it threatens your programme timing",
        "your programme manager",
        "You have 2 minutes at the weekly programme review. Lead with impact, give a recommendation.",
    ),
    (
        "you want to add a new sensor to the suspension system mid-programme",
        "the chief engineer and finance lead",
        "This is a change request. They need to understand the risk of NOT doing it, not just the cost.",
    ),
    (
        "a software bug was found in HIL testing that will delay your sign-off",
        "your line manager",
        "Keep it factual. What happened, what's the impact, what are you doing about it.",
    ),
    (
        "your team's workload is unsustainable and you need resource",
        "your engineering manager",
        "This is a business case, not a complaint. Quantify the risk to the programme.",
    ),
    (
        "you are recommending a new supplier over the current one for a damper component",
        "a cross-functional review panel (engineering, procurement, quality)",
        "They have different priorities. Address all three in under 90 seconds.",
    ),
    (
        "a test rider has flagged an unexpected handling characteristic — you believe it's a calibration issue, not a hardware fault",
        "the vehicle dynamics team",
        "Be precise about what the data shows and what you need from them.",
    ),
    (
        "you want to propose a new test process that would catch suspension faults earlier",
        "your team in a team meeting",
        "Sell the benefit without making the current process sound like a failure.",
    ),
    (
        "the suspension system passed all requirements but a senior engineer has a gut feel it's not right",
        "that senior engineer, one-on-one",
        "You need to hold your position respectfully. Lead with data.",
    ),
    (
        "you need to present your programme's status to senior leadership",
        "the VP of Engineering",
        "They want RAG status, top risk, and what decision they need to make. Nothing else.",
    ),
    (
        "a cost reduction proposal from procurement would compromise the suspension system's performance targets",
        "the procurement lead",
        "Translate the technical risk into a commercial and brand risk they'll understand.",
    ),
    (
        "you've identified a pattern across three programmes where the same type of connector is failing",
        "the quality director",
        "This is a systemic issue. Make the case for a cross-programme investigation.",
    ),
    (
        "you want to introduce a new simulation tool to reduce physical prototype testing",
        "your manager, in a 1-1",
        "Frame it as a risk reduction and cost saving, not just a cool tool.",
    ),
    (
        "a junior engineer on your team made a mistake that set back testing by a week",
        "your manager",
        "How do you describe what happened without blaming the individual?",
    ),
    (
        "you're applying for a senior engineer or technical lead role",
        "an interview panel of two engineering managers",
        "Describe your impact on mechatronic suspension systems in under 90 seconds.",
    ),
    (
        "your programme is on track but a dependency from another team is about to cause a slip",
        "the programme manager for that other team",
        "You need action from them. Be clear about the ask.",
    ),
]

WORK_AUDIENCES = [
    ("your programme manager",
     "Cares about timing, cost, and risk. Not technical detail — give them RAG and a clear ask."),
    ("a VP of Engineering",
     "Sees 10 programmes at once. Lead with status and the decision they need to make."),
    ("a supplier's technical lead",
     "Peer-to-peer. Be precise. They'll lose respect for vagueness."),
    ("procurement",
     "Thinks in cost and lead time. Translate every technical risk into a commercial consequence."),
    ("a new graduate joining your team",
     "Bright but no context. Build the picture before you get to the detail."),
    ("a test rider",
     "Feels everything but doesn't speak ECU. Use sensation and behaviour, not numbers."),
    ("your line manager in a 1-1",
     "Knows the domain. Be honest about problems. Don't bury the bad news."),
    ("the quality team",
     "Wants evidence, process, and a corrective action. No hand-waving."),
    ("a cross-functional review panel",
     "Engineering, finance, and programme all in the room. One message that works for all three."),
]

# ── Daily content ─────────────────────────────────────────────────────────────

def get_today_concept() -> str:
    return CONCEPTS[date.today().toordinal() % len(CONCEPTS)]


def get_today_audiences() -> list:
    rng = random.Random(date.today().toordinal())
    return rng.sample(AUDIENCES, 3)


def get_today_pitch() -> tuple:
    rng = random.Random(date.today().toordinal() + 999)
    return rng.choice(PITCH_SCENARIOS)


def get_today_work_scenario() -> tuple:
    rng = random.Random(date.today().toordinal() + 1999)
    return rng.choice(WORK_SCENARIOS)


def get_today_work_concept() -> str:
    return WORK_CONCEPTS[date.today().toordinal() % len(WORK_CONCEPTS)]


def get_today_work_audience() -> tuple:
    rng = random.Random(date.today().toordinal() + 2999)
    return rng.choice(WORK_AUDIENCES)


# ── Readability ───────────────────────────────────────────────────────────────

def _syllables(word: str) -> int:
    word = re.sub(r"[^a-z]", "", word.lower())
    if not word:
        return 0
    count, prev_vowel = 0, False
    for ch in word:
        v = ch in "aeiouy"
        if v and not prev_vowel:
            count += 1
        prev_vowel = v
    if word.endswith("e") and count > 1:
        count -= 1
    return max(1, count)


def flesch(text: str):
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    words = text.split()
    if not sentences or not words:
        return None, "—"
    score = (
        206.835
        - 1.015 * (len(words) / len(sentences))
        - 84.6 * (sum(_syllables(w) for w in words) / len(words))
    )
    score = round(max(0, min(100, score)), 1)
    if score >= 90:   label = "Very Easy"
    elif score >= 70: label = "Easy — conversational"
    elif score >= 60: label = "Standard — clear"
    elif score >= 50: label = "Fairly Difficult"
    else:             label = "Dense — try simplifying"
    return score, label


def avg_sentence_len(text: str) -> float:
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    words = text.split()
    if not sentences:
        return 0
    return round(len(words) / len(sentences), 1)


# ── Pitch analysis ────────────────────────────────────────────────────────────

FILLERS = [
    "basically", "literally", "actually", "honestly", "obviously",
    "you know", "kind of", "sort of", "i mean", "like", "just",
    "very", "really", "quite", "pretty much", "stuff", "things",
    "a lot of", "so yeah", "anyway",
]

PASSIVE_PATTERNS = [
    r"\b(is|are|was|were|be|been|being)\s+\w+ed\b",
    r"\b(is|are|was|were)\s+\w+en\b",
]

HOOK_SIGNALS = [
    r"\b(problem|broken|fail|frustrat|struggle|pain|waste|miss|gap|lack)\w*\b",
    r"\b(imagine|what if|every|most|million|billion|percent|%)\b",
    r"\b(we built|i built|we created|introducing|meet )\b",
]


def find_fillers(text: str) -> list:
    found = []
    lower = text.lower()
    for f in FILLERS:
        if re.search(r"\b" + re.escape(f) + r"\b", lower):
            found.append(f)
    return found


def find_passive(text: str) -> int:
    count = 0
    for pat in PASSIVE_PATTERNS:
        count += len(re.findall(pat, text, re.IGNORECASE))
    return count


def has_hook(text: str) -> bool:
    first_sentence = re.split(r"[.!?]", text)[0]
    lower = first_sentence.lower()
    for sig in HOOK_SIGNALS:
        if re.search(sig, lower, re.IGNORECASE):
            return True
    return False


def pitch_score(text: str) -> int:
    """0–100 score based on economy, fillers, passive voice, and hook."""
    words = text.split()
    fillers = find_fillers(text)
    passives = find_passive(text)
    hook = has_hook(text)

    score = 100
    # Word economy: ideal is 30–60 words
    if len(words) > 80:
        score -= 20
    elif len(words) > 60:
        score -= 10
    elif len(words) < 15:
        score -= 15

    score -= min(len(fillers) * 8, 24)   # up to -24 for fillers
    score -= min(passives * 7, 21)        # up to -21 for passive voice
    if not hook:
        score -= 15

    return max(0, min(100, score))


# ── Display ───────────────────────────────────────────────────────────────────

W = 58
HR  = "  " + "─" * W
HR2 = "  " + "═" * W


def clear():
    os.system("clear")


def banner(streak_explain: int, streak_pitch: int, mode: str, streak_work: int = 0):
    print()
    if mode == "pitch":
        print(f"  {'P I T C H   M O D E':^{W}}")
    elif mode == "work":
        print(f"  {'W O R K   M O D E':^{W}}")
    else:
        print(f"  {'E X P L A I N   I T':^{W}}")
    print(HR)
    parts = []
    if streak_explain > 0:
        parts.append(f"explain {streak_explain}d")
    if streak_pitch > 0:
        parts.append(f"pitch {streak_pitch}d")
    if streak_work > 0:
        parts.append(f"work {streak_work}d")
    if parts:
        best = max(streak_explain, streak_pitch, streak_work)
        fire = "🔥" if best >= 3 else "✦"
        print(f"  {fire} streak — {' · '.join(parts)}")
    else:
        print(f"  Day 1 — start your streak today")
    print()


def show_concept(concept: str):
    print(f"  Today's concept")
    print()
    print(f"      \033[1m{concept.upper()}\033[0m")
    print()


def show_explain_prompt(audience: str, hint: str, idx: int, total: int):
    print(f"  Audience {idx}/{total}:  \033[1m{audience}\033[0m")
    print(f"  Tip:          {hint}")
    print()
    print(HR)
    print(f"  Write your explanation. Blank line when done.")
    print(HR)
    print()


def show_pitch_prompt(subject: str, listener: str, context: str):
    print(f"  Pitch:     \033[1m{subject}\033[0m")
    print(f"  To:        \033[1m{listener}\033[0m")
    print(f"  Context:   {context}")
    print()
    print(HR)
    print(f"  Write your pitch. Blank line when done. (~30–60 words ideal)")
    print(HR)
    print()


def get_input() -> str:
    lines = []
    while True:
        try:
            line = input("  ")
        except (EOFError, KeyboardInterrupt):
            break
        if line == "" and lines:
            break
        if line:
            lines.append(line)
    return " ".join(lines).strip()


def show_their_text(text: str):
    print(f"  Your pitch:")
    print()
    for line in textwrap.wrap(text, width=W - 4):
        print(f"    {line}")
    print()


def show_explain_feedback(text: str, audience: str):
    words = text.split()
    score, label = flesch(text)
    asl = avg_sentence_len(text)

    print(HR)
    print(f"  RESULTS")
    print(HR)
    print()
    print(f"  Audience      {audience}")
    print(f"  Words         {len(words)}")
    print(f"  Avg sentence  {asl} words")
    if score is not None:
        blen = int(score / 100 * 30)
        print(f"  Readability   {score:>5}/100  {'█' * blen}{'░' * (30 - blen)}")
        print(f"                {label}")
    print()

    if len(words) > 90:
        tip = "That's a lot of words. What can you cut without losing the idea?"
    elif asl > 22:
        tip = "Long sentences. Try splitting one in two — clarity lives in short bursts."
    elif score is not None and score < 55:
        tip = "Readability is low. Swap one formal word for a plain everyday one."
    elif len(words) < 10:
        tip = "A bit short. Can you add one concrete example or analogy?"
    elif score is not None and score >= 65 and len(words) <= 70:
        tip = "Clean and concise. Well done."
    else:
        tip = "Try reading it aloud — if it sounds natural, it probably reads well."

    print(f"  → {tip}")
    print()


def show_pitch_feedback(text: str):
    words = text.split()
    fillers = find_fillers(text)
    passives = find_passive(text)
    hook = has_hook(text)
    score = pitch_score(text)

    print(HR)
    print(f"  PITCH ANALYSIS")
    print(HR)
    print()

    # Overall score bar
    blen = int(score / 100 * 30)
    print(f"  Score         {score:>3}/100  {'█' * blen}{'░' * (30 - blen)}")
    print()

    # Word economy
    wc = len(words)
    if wc <= 60:
        economy = f"{wc} words  ✓ tight"
    elif wc <= 80:
        economy = f"{wc} words  ~ a little long"
    else:
        economy = f"{wc} words  ✗ cut this down"
    print(f"  Economy       {economy}")

    # Hook
    hook_str = "✓ opens with a problem or claim" if hook else "✗ no hook detected — start with a problem or bold claim"
    print(f"  Hook          {hook_str}")

    # Fillers
    if fillers:
        print(f"  Fillers       ✗ found: {', '.join(fillers)}")
    else:
        print(f"  Fillers       ✓ none")

    # Passive voice
    if passives == 0:
        print(f"  Passive voice ✓ none")
    else:
        print(f"  Passive voice ✗ {passives} instance{'s' if passives > 1 else ''} — use active verbs")

    print()

    # One coaching tip
    if not hook:
        tip = "Lead with the problem or a surprising fact. Don't bury it."
    elif fillers:
        tip = f"Cut \"{fillers[0]}\" — it adds no meaning and softens your authority."
    elif passives > 0:
        tip = "Rewrite one passive sentence as active. 'X does Y' beats 'Y is done by X'."
    elif wc > 80:
        tip = "Pick one sentence and delete it entirely. Does the pitch still work? Good."
    elif score >= 85:
        tip = "Strong pitch. Now practise saying it out loud in one breath."
    else:
        tip = "Make the listener feel the problem before you offer the solution."

    print(f"  → {tip}")
    print()


def show_complete(mode: str, streak: int):
    print(HR2)
    if mode == "pitch":
        print(f"  Pitch done for today!")
    else:
        print(f"  All 3 explanations done for today!")
    if streak > 0:
        print(f"  Streak: {streak} day{'s' if streak > 1 else ''}. See you tomorrow.")
    print(HR2)
    print()


# ── Work mode analysis ────────────────────────────────────────────────────────

HEDGE_WORDS = [
    "i think", "i feel", "i believe", "i suppose", "i guess",
    "maybe", "perhaps", "possibly", "probably", "might",
    "kind of", "sort of", "a bit", "fairly", "quite",
    "hopefully", "i'm not sure but", "if that makes sense",
    "just wanted to", "just to flag", "not sure if",
]

RECOMMENDATION_SIGNALS = [
    r"\b(recommend|propose|suggest|my view|my recommendation|we should|we need to|i'm asking|the ask is|next step|action)\b",
]

IMPACT_SIGNALS = [
    r"\b(risk|delay|cost|week|day|month|miss|slip|impact|affect|block|critical|deadline|programme|milestone)\b",
]

QUANTIFIER_SIGNALS = [
    r"\b\d+\s*(week|day|month|hour|unit|part|percent|%|£|\$|k|m)\b",
    r"\b(two|three|four|five|six|seven|eight|nine|ten)\s+(week|day|month|part|unit)\b",
    r"\ba\s+(week|day|month|year)\b",
]


def find_hedges(text: str) -> list:
    found = []
    lower = text.lower()
    for h in HEDGE_WORDS:
        if re.search(r"\b" + re.escape(h) + r"\b", lower):
            found.append(h)
    return found


def has_recommendation(text: str) -> bool:
    lower = text.lower()
    for sig in RECOMMENDATION_SIGNALS:
        if re.search(sig, lower, re.IGNORECASE):
            return True
    return False


def has_impact(text: str) -> bool:
    lower = text.lower()
    for sig in IMPACT_SIGNALS:
        if re.search(sig, lower, re.IGNORECASE):
            return True
    return False


def has_quantifier(text: str) -> bool:
    for sig in QUANTIFIER_SIGNALS:
        if re.search(sig, text, re.IGNORECASE):
            return True
    return False


def structure_score(text: str) -> int:
    """0–100 score for management communication quality."""
    words = text.split()
    hedges = find_hedges(text)
    rec = has_recommendation(text)
    impact = has_impact(text)
    quant = has_quantifier(text)

    score = 100
    score -= min(len(hedges) * 10, 30)   # up to -30 for hedging
    if not rec:
        score -= 25                        # no clear recommendation/ask
    if not impact:
        score -= 20                        # no impact stated
    if not quant:
        score -= 10                        # no numbers
    if len(words) > 100:
        score -= 15
    elif len(words) < 15:
        score -= 10

    return max(0, min(100, score))


def show_work_prompt(concept: str, audience: str, audience_hint: str,
                     situation: str, listener: str, sit_context: str):
    print(f"  ┌─ PART 1: EXPLAIN ──────────────────────────────────────┐")
    print()
    print(f"  Concept:   \033[1m{concept}\033[0m")
    print(f"  Audience:  \033[1m{audience}\033[0m")
    print(f"  Tip:       {audience_hint}")
    print()
    print(HR)
    print(f"  Write your explanation. Blank line when done.")
    print(HR)
    print()


def show_work_scenario_prompt(situation: str, listener: str, context: str):
    print()
    print(f"  ┌─ PART 2: COMMUNICATE ──────────────────────────────────┐")
    print()
    print(f"  Situation: \033[1m{situation}\033[0m")
    print(f"  To:        \033[1m{listener}\033[0m")
    print(f"  Context:   {context}")
    print()
    print(HR)
    print(f"  Write what you'd say. Blank line when done.")
    print(HR)
    print()


def show_work_explain_feedback(text: str, audience: str):
    words = text.split()
    score, label = flesch(text)
    asl = avg_sentence_len(text)
    hedges = find_hedges(text)

    print(HR)
    print(f"  PART 1 RESULTS — Explanation")
    print(HR)
    print()
    print(f"  Audience      {audience}")
    print(f"  Words         {len(words)}")
    print(f"  Avg sentence  {asl} words")
    if score is not None:
        blen = int(score / 100 * 30)
        print(f"  Readability   {score:>5}/100  {'█' * blen}{'░' * (30 - blen)}")
        print(f"                {label}")
    if hedges:
        print(f"  Hedging       ✗ found: {', '.join(hedges)}")
    else:
        print(f"  Hedging       ✓ none")
    print()

    if hedges:
        tip = f"Cut \"{hedges[0]}\" — state it directly. Confidence is clarity."
    elif asl > 20:
        tip = "Shorter sentences. Stakeholders scan, they don't read."
    elif score is not None and score < 55:
        tip = "Too dense. One plain sentence per idea."
    elif score is not None and score >= 65:
        tip = "Clear. Now practise saying it without looking at the page."
    else:
        tip = "Read it from a stakeholder's POV — what question does it leave unanswered?"

    print(f"  → {tip}")
    print()


def show_work_scenario_feedback(text: str, listener: str):
    words = text.split()
    hedges = find_hedges(text)
    rec = has_recommendation(text)
    impact = has_impact(text)
    quant = has_quantifier(text)
    passives = find_passive(text)
    score = structure_score(text)

    print(HR)
    print(f"  PART 2 RESULTS — Communication")
    print(HR)
    print()

    blen = int(score / 100 * 30)
    print(f"  Score         {score:>3}/100  {'█' * blen}{'░' * (30 - blen)}")
    print()
    print(f"  Audience      {listener}")
    print(f"  Words         {len(words)}")
    print()

    rec_str   = "✓ present"                             if rec    else "✗ missing — end with a clear ask or recommendation"
    impact_str = "✓ present"                            if impact else "✗ missing — state the consequence of inaction"
    quant_str  = "✓ present"                            if quant  else "✗ missing — add at least one number (time, cost, risk)"
    hedge_str  = "✓ none"                               if not hedges else f"✗ found: {', '.join(hedges[:3])}"
    passive_str = "✓ none"                              if not passives else f"✗ {passives} instance{'s' if passives > 1 else ''}"

    print(f"  Recommendation  {rec_str}")
    print(f"  Impact stated   {impact_str}")
    print(f"  Quantified      {quant_str}")
    print(f"  Hedging         {hedge_str}")
    print(f"  Passive voice   {passive_str}")
    print()

    # Prioritised coaching tip
    if not rec:
        tip = "End with the ask. 'I need X by Y' or 'My recommendation is Z.' Make it impossible to miss."
    elif not impact:
        tip = "State what happens if nothing changes. Managers act on consequences, not problems."
    elif not quant:
        tip = "Add a number. 'Two weeks', '£15k', '3 programmes affected'. Numbers create urgency."
    elif hedges:
        tip = f"Remove \"{hedges[0]}\". You know your domain — speak like it."
    elif passives > 0:
        tip = "Rewrite one passive as active. 'The delay was caused by...' → 'The supplier missed...'"
    elif score >= 85:
        tip = "Strong. Now cut one sentence — the strongest version is always shorter."
    else:
        tip = "Structure: situation → impact → recommendation → ask. In that order."

    print(f"  → {tip}")
    print()


# ── Modes ─────────────────────────────────────────────────────────────────────

def run_explain(history: dict, streak_e: int, streak_p: int):
    today = str(date.today())
    concept = get_today_concept()
    audiences = get_today_audiences()

    rec = history.get(today, {})
    done = rec.get("explain_done", [])

    next_idx = next((i for i in range(len(audiences)) if i not in done), None)

    clear()
    banner(streak_e, streak_p, "explain")
    show_concept(concept)

    if next_idx is None:
        print(f"  All 3 explanations done today. Come back tomorrow.")
        print(f"  Try  python3 game.py --pitch  for today's pitch challenge.")
        print()
        return

    if done:
        print(f"  {len(done)}/3 done today. Picking up where you left off.")
        print()

    audience_name, audience_hint = audiences[next_idx]
    show_explain_prompt(audience_name, audience_hint, next_idx + 1, len(audiences))

    text = get_input()
    if not text:
        print("\n  Nothing written. Come back when you're ready!\n")
        return

    clear()
    banner(streak_e, streak_p, "explain")
    show_concept(concept)
    print(f"  Your explanation:")
    print()
    for line in textwrap.wrap(text, width=W - 4):
        print(f"    {line}")

    show_explain_feedback(text, audience_name)

    done.append(next_idx)
    rec["explain_done"] = done
    history[today] = rec
    save_history(history)

    if len(done) == len(audiences):
        show_complete("explain", get_streak(history, "explain_done"))
    else:
        print(f"  {len(done)}/3 done. Run again for audience {next_idx + 2}.")
        print()

    print(HR)
    print()


def run_pitch(history: dict, streak_e: int, streak_p: int):
    today = str(date.today())
    subject, listener, context = get_today_pitch()

    rec = history.get(today, {})
    already_done = rec.get("pitch_done", False)

    clear()
    banner(streak_e, streak_p, "pitch")

    if already_done:
        print(f"  Today's pitch is done. Come back tomorrow for a new scenario.")
        print()
        return

    show_pitch_prompt(subject, listener, context)

    text = get_input()
    if not text:
        print("\n  Nothing written. Come back when you're ready!\n")
        return

    clear()
    banner(streak_e, streak_p, "pitch")
    show_their_text(text)
    show_pitch_feedback(text)

    rec["pitch_done"] = True
    history[today] = rec
    save_history(history)

    new_streak = get_streak(history, "pitch_done")
    show_complete("pitch", new_streak)

    print(HR)
    print()


def run_work(history: dict, streak_e: int, streak_p: int, streak_w: int):
    today = str(date.today())
    concept = get_today_work_concept()
    audience_name, audience_hint = get_today_work_audience()
    situation, listener, sit_context = get_today_work_scenario()

    rec = history.get(today, {})
    work_state = rec.get("work_state", "pending")  # pending | explained | done

    clear()
    banner(streak_e, streak_p, "work", streak_w)

    if work_state == "done":
        print(f"  Today's work challenge is complete. See you tomorrow.")
        print()
        return

    if work_state == "pending":
        # Part 1: explain a technical concept to a work audience
        print(f"  Today's challenge is in two parts.")
        print(f"  Part 1 — explain a concept to a work stakeholder.")
        print(f"  Part 2 — communicate a real work situation.")
        print()
        show_work_prompt(concept, audience_name, audience_hint,
                         situation, listener, sit_context)

        text = get_input()
        if not text:
            print("\n  Nothing written. Come back when you're ready!\n")
            return

        clear()
        banner(streak_e, streak_p, "work", streak_w)
        print(f"  Your explanation:")
        print()
        for line in textwrap.wrap(text, width=W - 4):
            print(f"    {line}")

        show_work_explain_feedback(text, audience_name)

        rec["work_state"] = "explained"
        history[today] = rec
        save_history(history)

        print(f"  Part 1 done. Run again for Part 2.")
        print()
        print(HR)
        print()
        return

    # Part 2: communicate a situation
    print(f"  Part 1 done. Now Part 2 — communication under pressure.")
    show_work_scenario_prompt(situation, listener, sit_context)

    text = get_input()
    if not text:
        print("\n  Nothing written. Come back when you're ready!\n")
        return

    clear()
    banner(streak_e, streak_p, "work", streak_w)
    print(f"  Your communication:")
    print()
    for line in textwrap.wrap(text, width=W - 4):
        print(f"    {line}")

    show_work_scenario_feedback(text, listener)

    rec["work_state"] = "done"
    history[today] = rec
    save_history(history)

    new_streak = get_streak(history, "work_state")
    print(HR2)
    print(f"  Work challenge complete!")
    if new_streak > 0:
        print(f"  Work streak: {new_streak} day{'s' if new_streak > 1 else ''}.")
    print(HR2)
    print()


# ── Entry point ───────────────────────────────────────────────────────────────

def run():
    if "--pitch" in sys.argv:
        mode = "pitch"
    elif "--work" in sys.argv:
        mode = "work"
    else:
        mode = "explain"

    history = load_history()
    streak_e = get_streak(history, "explain_done")
    streak_p = get_streak(history, "pitch_done")
    streak_w = get_streak(history, "work_state")

    if mode == "pitch":
        run_pitch(history, streak_e, streak_p)
    elif mode == "work":
        run_work(history, streak_e, streak_p, streak_w)
    else:
        run_explain(history, streak_e, streak_p)


if __name__ == "__main__":
    run()
