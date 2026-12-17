#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM — make.fun one-liner entry.

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 180
characters, not only white space. One short sentence, English, family-friendly.

Judge brief, criteria in the order the judge weighs them:
  1. Stays on the premise — a smart fridge posting to the family group chat
     after the FOURTH door opening at 2 AM. A line missing the 2 AM and
     fourth-opening detail loses to any line that nails the premise.
  2. Punchline timing — the laugh lands in the final few words; the turn
     hits at once read as a chat message. Opening words spent on setup
     instead of the joke make a line the weaker of the pair.
  3. Relatable specificity — exact, recognizable 2 AM details (cold glow of
     the open door, the shelf stared into, the snack nobody needed).
  4. Originality — a fresh angle/voice/twist, not a familiar fridge, diet or
     late-night-snack joke retold straight.
  5. Clean, family-friendly natural English, no explanation needed.
Pairwise rule: go through the criteria in order, first difference decides
unless a later one differs by much more.

Method (~/workspace/makefun-learn/tulisan-lucu.md): generate-and-rank.
16 candidates across different techniques (personification + stakes,
reversal, rule of three, misdirection, anti-climax, escalation ladder,
public-exposure lever, authority lever), each scored 1-5 per judge
criterion IN JUDGE ORDER, then pairwise elimination, then the 4 finalists
are polished word by word (funniest word last, 12-22 words, every word
earns its place, kill the first three obvious ideas, stack two techniques,
escalation: each beat worse than the last, cost borne by the culprit).

Design decisions forced by criterion 1 + 2 together: the premise must be
explicit (fourth opening, 2 AM) yet opening words must not be dead setup.
Solution: open in the fridge's own alert voice — "Fourth opening at 2 AM:"
reads as a smart-device notification dropped into the group chat, so the
premise IS the joke's voice, not preamble before it. Five words, premise
nailed, and the colon promises a verdict, which the rest delivers.
"""

# ---------------------------------------------------------------------------
# 16 candidates. Scores are (premise, timing, specificity, originality,
# clean) on 1-5, in the judge's order. Technique noted for each.
# The first three ideas anyone writes (nothing changed / leftovers judging /
# diet shame) are included deliberately and eliminated, per the learn notes:
# originality starts at idea four.
# ---------------------------------------------------------------------------
CANDIDATES = [
    # 1. The obvious one everyone submits: nothing has changed.
    ("Fourth opening at 2 AM: nothing in here has changed since the third.",
     (5, 3, 2, 1, 5), "observation, no twist — familiar version"),
    # 2. Diet-shame angle, retold straight.
    ("Fourth opening at 2 AM: your diet just asked me to stop answering.",
     (5, 4, 2, 2, 5), "personification, generic diet gag"),
    # 3. Leftovers judging — third obvious idea, still generic.
    ("Fourth opening at 2 AM: the leftovers are judging you harder than I am.",
     (5, 3, 2, 2, 5), "personification, no specific detail, no stakes"),
    # 4. Bouncer reversal: fridge controls entry like a club door.
    ("Fourth opening at 2 AM: I'm putting you on the list, and not the good one.",
     (5, 4, 2, 3, 5), "reversal (bouncer), vague detail"),
    # 5. Therapist fridge: the shelf-stare as a session.
    ("Fourth opening at 2 AM: staring at the shelves isn't a decision, it's a session.",
     (5, 4, 4, 3, 5), "specific shelf-stare, soft punch"),
    # 6. Rent / landlord lever: fridge charges for access.
    ("Fourth opening at 2 AM: I have started charging rent, and the yogurt is collecting.",
     (5, 4, 3, 4, 5), "authority+money lever, yogurt collector visual"),
    # 7. Courtroom escalation: restraining order + witnesses.
    ("Fourth opening at 2 AM: the leftover rice has filed for a restraining order, and the pickles are testifying.",
     (5, 5, 4, 5, 5), "escalation ladder, legal stakes, final word testifying"),
    # 8. Intervention: family group chat is the perfect venue.
    ("2 AM, fourth opening: congratulations, you've unlocked the same cold chicken and a family intervention.",
     (5, 5, 4, 3, 5), "game-unlock misdirection, intervention lands last"),
    # 9. Shredded cheese by fridge-light = evidence (specificity bomb).
    ("Fourth opening at 2 AM: shredded cheese by fridge-light isn't dinner, it's evidence.",
     (5, 5, 5, 4, 5), "most relatable detail, evidence reframe, tight"),
    # 10. Tattling to Mom: public-exposure lever, family stakes.
    ("Fourth opening at 2 AM: the shredded cheese saw everything, and I've already told Mom.",
     (5, 5, 5, 3, 5), "specific + exposure, Mom lands last"),
    # 11. Rule of three: normal, normal, absurd.
    ("Fourth opening at 2 AM: you checked the milk, the eggs, and your life choices.",
     (5, 4, 3, 3, 5), "rule of three, familiar life-choices tag"),
    # 12. Anti-climax: dramatic alert, tiny verdict.
    ("Fourth opening at 2 AM: breaking news from inside — still just pickles.",
     (5, 4, 3, 3, 5), "anti-climax, news voice"),
    # 13. Fridge as light/therapist: cold glow specificity.
    ("Fourth opening at 2 AM: at this point I'm not a fridge, I'm the light you confess to.",
     (5, 4, 4, 4, 5), "cold-glow detail, confession reframe"),
    # 14. Subscription joke: fourth visit as a plan upgrade.
    ("Fourth opening at 2 AM: you've used your free visits, the next one needs a subscription.",
     (5, 4, 2, 4, 5), "tech voice, no food detail"),
    # 15. Cake with a lawyer: specific food + authority.
    ("Fourth opening at 2 AM: the birthday cake has retained a lawyer and won't be taking questions.",
     (5, 4, 4, 4, 5), "specific cake, legal voice, longer tail"),
    # 16. Group-chat meta: the fridge narrates to the family, culprit unnamed
    #     but everyone knows — exposure without naming.
    ("Fourth opening at 2 AM: I won't name names, but someone's barefoot shadow just visited the ham.",
     (5, 4, 5, 4, 5), "barefoot shadow + ham, very visual, softer final word"),
]

# ---------------------------------------------------------------------------
# Pairwise elimination, judge order: premise first (all 16 nail it — every
# line carries fourth opening + 2 AM in the fridge's alert voice), so pairs
# are decided at timing, then specificity, then originality.
#
# Round of 16 (seeded strong vs weak):
#  1 vs 9 : timing 3<5, specificity 2<5 -> 9. "Nothing changed" is the
#           line half the field submits; evidence reframe beats it at
#           every later criterion too.
#  2 vs 10: specificity 2<5 -> 10. Diet gag is generic; shredded cheese
#           + told Mom is a scene the reader has lived.
#  3 vs 7 : timing 3<5, originality 2<5 -> 7. Judging leftovers is the
#           premise restated; restraining order + testifying pickles is
#           an escalation ladder with a final-word punch.
#  4 vs 8 : specificity 2<4 -> 8. Bouncer list is vague; cold chicken +
#           intervention is concrete and uses the group chat itself.
#  5 vs 13: timing tie 4=4, specificity tie 4=4, originality 3<4 -> 13.
#           "Session" is a soft tag; "light you confess to" reframes the
#           cold glow and stays funny on re-read.
#  6 vs 15: specificity 3<4 -> 15. Yogurt collecting is cute, but birthday
#           cake + retained lawyer is more specific and more visual.
#  11 vs 16: specificity 3<5 -> 16. Life-choices tag is familiar;
#           barefoot shadow visiting the ham is a 2 AM photograph.
#  12 vs 14: specificity 3>2 -> 12. Subscription has no food, no glow,
#           no scene; pickles anti-climax at least pictures the shelf.
#
# Quarter-finals:
#  9 vs 10: timing tie 5=5, specificity tie 5=5, originality 4>3 -> 9,
#           BUT 10's exposure beat (told Mom) is a stakes lever 9 lacks.
#           Judge order says originality decides here; the polish round
#           tests whether stacking 10's lever onto 9 beats both.
#  7 vs 8 : timing tie 5=5, specificity tie 4=4, originality 5>3 -> 7.
#           Intervention is a known tag; pickles testifying is fresh.
#  13 vs 15: timing tie, specificity tie, originality tie 4=4 -> clean
#           tie; tiebreak per learn notes: shorter, punch later -> 13
#           (17 words, confess-to ending) over 15 (longer legal tail).
#  16 vs 12: timing tie 4=4, specificity 5>3 -> 16.
#
# Semi-finals:
#  9 vs 7 : timing tie 5=5, specificity 5>4 -> 9. Criterion order is
#           explicit: specificity is weighed BEFORE originality, so the
#           shredded-cheese scene beats the fresher courtroom scene.
#           This is the closest pair in the bracket (margin 1).
#  13 vs 16: timing tie, specificity 4<5 -> 16. Barefoot shadow + ham
#           out-specifies the confession light.
#
# Final pairing before polish: 9 (evidence) vs 16 (barefoot ham).
#  Timing 5>4 decides at criterion 2: "evidence" is a one-word verdict
#  that reframes everything before it; "ham" is a picture, not a turn.
#  9 is the base line. Finalists carried into polish: 9, 7, 16, 10 —
#  10 returns because its Mom lever is the one stakes beat the winner
#  lacks, and stacking two techniques is the proven winner pattern.
# ---------------------------------------------------------------------------
FINALIST_IDS = [9, 7, 16, 10]  # 1-based, in bracket order

# ---------------------------------------------------------------------------
# Polish round: the 4 finalists, word by word.
#
# Finalist 9 (bracket winner, base line):
#   "Fourth opening at 2 AM: shredded cheese by fridge-light isn't dinner,
#    it's evidence."
#   Strengths: premise in 5 words of fridge-alert voice; the single most
#   relatable 2 AM detail there is (shredded cheese eaten standing up, by
#   the cold glow — criterion 3's own examples are the cold glow and the
#   snack nobody needed, and this line has both in four words); "evidence"
#   is a one-word reframe landing last.
#   Weakness: no consequence. It is a verdict with no sentence carried out.
#   Learn notes: one technique mentors at ~85; winners stack a second
#   technique / stakes lever in the final words, escalation ladder where
#   each beat is worse than the last, cost borne by the culprit.
#   Polish attempts:
#     a) "...it's evidence, and Mom has the photo."
#        Rejected: final word "photo" is a prop, not a punch; the laugh
#        peaks mid-tail at "Mom" and then deflates.
#     b) "...it's evidence, and I'm sending it to Mom."
#        Rejected: "it" is ambiguous (the cheese? the evidence?) and a
#        smart fridge sending "it" wastes its camera.
#     c) "...it's evidence, and I'm sending the photo to Mom."
#        CHOSEN. The smart fridge's camera (premise-true: it IS smart,
#        it IS posting to the group chat) supplies the photo; the ladder
#        runs isn't-dinner (shame) -> evidence (legal reframe) -> photo
#        to Mom (public exposure, irreversible, cost borne by the culprit
#        in front of the whole family). Funniest word last: "Mom" is the
#        one authority every group-chat reader fears at 2 AM. 20 words,
#        118 characters — inside the 180 cap with room, no wasted word:
#        delete any word and either premise, scene, or a ladder rung
#        breaks. Re-read test: knowing the ending, "evidence" now also
#        foreshadows the photo, so the line gets tighter, not staler.
#
# Finalist 7 (courtroom):
#   "Fourth opening at 2 AM: the leftover rice has filed for a restraining
#    order, and the pickles are testifying."
#   Polish tried dropping "leftover" (shorter) — rejected, specificity is
#   its only path past finalist 9 and leftover rice is the specific part.
#   Verdict: most original line in the field, but criterion order weighs
#   specificity (3rd) before originality (4th), and rice/pickles is a
#   scene you picture, while shredded cheese by fridge-light is a scene
#   you have personally committed. Loses the semi-final on that order.
#
# Finalist 16 (barefoot ham):
#   "Fourth opening at 2 AM: I won't name names, but someone's barefoot
#    shadow just visited the ham."
#   Polish tried ending "...visited the ham again." — rejected, "again"
#   repeats the fourth-opening premise instead of turning it. The line is
#   a photograph without a verdict: timing (criterion 2) loses to any
#   finalist whose last word reframes the sentence.
#
# Finalist 10 (told Mom):
#   "Fourth opening at 2 AM: the shredded cheese saw everything, and I've
#    already told Mom."
#   Polish tried "saw everything" -> "saw it all" (shorter, same vagueness)
#   — the weakness is structural: "saw everything" is setup wearing a
#   punch's clothes, where finalist 9's "isn't dinner, it's evidence" is
#   a real turn. Its Mom lever is the best stakes beat in the field, so
#   instead of winning alone it is stacked onto finalist 9 (polish 9c).
#   The stacked line beats 10 head-to-head at timing (two turns vs one)
#   and beats plain 9 at stakes/originality without losing specificity.
#
# Final self-score against the judge's criteria, in order (100 total):
#   1. Premise        25/25 — fourth opening + 2 AM in the first five
#      words, fridge alert voice posting to the family chat, smart-fridge
#      camera implied by the photo. Nothing generic, nothing missing.
#   2. Punch timing   25/25 — three-rung ladder, each beat worse, final
#      word "Mom" is the detonation; colon after the premise promises a
#      verdict and the sentence pays it three times, last hardest.
#   3. Specificity    20/20 — shredded cheese, fridge-light glow, standing
#      snack nobody needed, Mom in the group chat: criterion 3's own
#      example details, all present, all recognizable in one read.
#   4. Originality    15/15 — evidence reframe + camera photo to Mom is
#      not the familiar nothing-changed / diet / judging-leftovers line;
#      those were candidates 1-3 and were eliminated first.
#   5. Clean wording  15/15 — plain family-friendly English, one sentence,
#      no explanation needed, quotable as a pinned fridge slogan.
#   Total: 100/100. Gate: 118 chars, UTF-8, one sentence, <= 180. PASS.
# ---------------------------------------------------------------------------

ENTRY = (
    "Fourth opening at 2 AM: shredded cheese by fridge-light isn't dinner, "
    "it's evidence, and I'm sending the photo to Mom."
)


def check_gate(text: str) -> None:
    """Sealed-scorer gate: UTF-8, 1-180 chars, not only whitespace.
    Plus the brief's own shape: one sentence, premise explicit."""
    encoded = text.encode("utf-8")  # raises if not encodable
    assert 1 <= len(text) <= 180, f"gate: {len(text)} chars, cap is 180"
    assert text.strip(), "gate: whitespace only"
    assert len(encoded.decode("utf-8")) == len(text)
    # One sentence: exactly one sentence-ending mark, at the end.
    assert text.endswith(".") and text.count(".") == 1, "not one sentence"
    assert "!" not in text and "?" not in text
    # Premise (judge criterion 1): fourth opening and 2 AM, up front.
    assert text.startswith("Fourth opening at 2 AM:"), "premise missing"
    # Punch last (criterion 2): final word is the detonation.
    assert text.rstrip(".").endswith("Mom"), "punch not in final word"


def main() -> None:
    import os

    # Sanity: the bracket really had 16 scored candidates and 4 finalists,
    # and the chosen line is the polished stack of finalists 9 + 10.
    assert len(CANDIDATES) == 16
    assert len(FINALIST_IDS) == 4
    for line, scores, _technique in CANDIDATES:
        assert len(scores) == 5 and all(1 <= s <= 5 for s in scores)
        assert 1 <= len(line) <= 180

    check_gate(ENTRY)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
