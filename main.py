#!/usr/bin/env python3
"""
The Strangest Gift Tag Under the Christmas Tree (make.fun bounty entry).

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 120
characters, not only white space. Only a valid entry is judged. No
To/From format is required by the brief, but a tag that reads as a tag
cannot be mistaken for a generic Christmas one-liner.

Judge criteria, in the order the house judge is briefed to weigh them:
  1. Is one fictional Christmas gift tag; loses to any tag on subject.
  2. Is original rather than a familiar or recycled joke.
  3. Delivers humor or an unexpected twist that makes a reader laugh,
     want to know what happened, or see a familiar gift in a surprising
     new way.
  4. Is clear, readable English and self-contained.
  5. Uses brevity effectively within the 120-character limit.

Method (from the one-liner learning notes): kill the first obvious
ideas (socks from Grandma, coal in the stocking, regifting, Santa's
naughty list, itchy sweater, keep-the-receipt -- in a field of 2,523
entries those clusters are saturated), generate many candidates across
different mechanisms, score each against the judge's criteria in order,
eliminate pairwise, polish the finalists, punch word last, and stack a
second beat in the final words.
"""

# ----------------------------------------------------------------------
# Twenty candidates, each scored 0-10 per judge criterion in brief
# order: (tag, originality, twist, clarity, brevity).
# ----------------------------------------------------------------------

CANDIDATES = [
    {
        "line": "To: Dad. From: the socks. We know we're the backup gift. "
                "We brought reinforcements: underwear.",
        "scores": (10, 4, 6, 10, 8),
        "note": "Socks-as-disappointing-gift is the single most crowded "
                "cluster in any Christmas field; the underwear beat "
                "cannot rescue originality (criterion 2).",
    },
    {
        "line": "To: Santa. From: the naughty list. I got promoted. "
                "I decide now.",
        "scores": (10, 4, 6, 10, 9),
        "note": "Naughty-list reversal is stock; short and clear, but "
                "thousands of entries will stand on the same list.",
    },
    {
        "line": "To: Grandma. From: the sweater. He'll wear me once, for "
                "the photo. We both know. Smile anyway.",
        "scores": (10, 5, 7, 10, 8),
        "note": "Warm wince and the photo detail is specific, but the "
                "unworn-sweater premise is familiar Christmas furniture.",
    },
    {
        "line": "To: Mom. From: the glitter. I live in the carpet now. "
                "And your hair. Forever.",
        "scores": (10, 5, 7, 10, 9),
        "note": "Glitter-is-forever is a well-travelled joke; the "
                "escalation carpet-to-hair is good delivery of a known "
                "idea, which criterion 2 punishes.",
    },
    {
        "line": "To: the cat. From: the empty box. The $80 bed is yours "
                "too, but we both know.",
        "scores": (10, 4, 6, 10, 8),
        "note": "Cat-prefers-box is perhaps the most recycled pet joke "
                "alive; the price tag only decorates it.",
    },
    {
        "line": "To: Santa. From: the reindeer. We unionized. The sleigh "
                "now has weekends.",
        "scores": (10, 6, 7, 10, 9),
        "note": "Unionised reindeer is a clean reversal, but labour-"
                "dispute-at-the-North-Pole is a known cartoon frame.",
    },
    {
        "line": "To: the dog. From: the ham. I know what you did. I was "
                "on the counter. I forgive nothing.",
        "scores": (10, 7, 7, 10, 8),
        "note": "The victim testifies: specific counter, real grudge. "
                "Dog-steals-ham is familiar, the ham's voice is not.",
    },
    {
        "line": "To: Dad. From: the smoke alarm. Sorry about the turkey. "
                "We both did our best.",
        "scores": (10, 7, 7, 10, 9),
        "note": "Warm and visual -- the alarm as Dad's fellow sufferer. "
                "The laugh is gentle recognition, no second beat.",
    },
    {
        "line": "To: Santa. From: the cookies. One of us is oatmeal "
                "raisin. Choose wisely.",
        "scores": (10, 7, 8, 10, 9),
        "note": "Oatmeal-raisin as Russian roulette is specific and "
                "instantly pictured; 'choose wisely' is a borrowed "
                "movie phrase, which costs a little originality.",
    },
    {
        "line": "To: Aunt May. From: the fruitcake. Third Christmas "
                "together. I'm family now. Put me in the will.",
        "scores": (10, 7, 8, 10, 8),
        "note": "Regifted fruitcake escalates to inheritance claim -- "
                "the will is the stakes lever. Fruitcake itself is a "
                "stock prop, the legal claim is the fresh part.",
    },
    {
        "line": "To: the reindeer. From: the carrot. I volunteered. "
                "Nobody mentioned the teeth.",
        "scores": (10, 8, 8, 10, 9),
        "note": "The carrot left out for reindeer tells its side; "
                "'teeth' detonates last and reframes a sweet ritual "
                "as a workplace hazard. Cute more than laugh-out-loud.",
    },
    {
        "line": "To: Mom. From: the leftovers. Day four. We've formed a "
                "government. The ham is president.",
        "scores": (10, 8, 8, 10, 8),
        "note": "Absurd escalation with a specific office-holder. "
                "Funny, but leftovers are Boxing Day more than the "
                "gift under the tree, so the tag frame strains.",
    },
    {
        "line": "To: Grandma. From: the video call. You're on mute. "
                "You've been on mute since Thanksgiving.",
        "scores": (10, 7, 8, 10, 8),
        "note": "Instantly recognised and the Thanksgiving callback "
                "raises stakes; mute jokes are common, the duration "
                "is the twist.",
    },
    {
        "line": "To: Dad. From: the instruction manual. Page 47 explains "
                "the extra screws. You never read me.",
        "scores": (10, 8, 7, 10, 9),
        "note": "Page 47 and the leftover screws are specific; the "
                "grievance is mild and the punch is a complaint, "
                "not a turn.",
    },
    {
        "line": "To: Uncle Ray. From: the eggnog. You told us everything. "
                "The couch took notes.",
        "scores": (10, 8, 9, 10, 9),
        "note": "Finalist. Wince plus curiosity: what did he tell? "
                "The couch as witness is visual, 'notes' lands last, "
                "and the reader wants the story the brief asks for.",
    },
    {
        "line": "To: the Elf on the Shelf. From: the kids. We moved you "
                "last night. Sleep tight.",
        "scores": (10, 7, 9, 10, 9),
        "note": "Finalist. The watched reverse the surveillance and "
                "threaten the watcher; 'sleep tight' is a perfect "
                "last beat. Elf-revenge is a growing trope, though.",
    },
    {
        "line": "To: Dad. From: the Christmas lights. One bulb is out. "
                "Good luck. It's me. I'm Greg.",
        "scores": (10, 9, 8, 9, 9),
        "note": "Finalist. The dead bulb introduces itself by name -- "
                "the most original image here and it stays funny on "
                "reread. 'Greg' is pure absurdity, so clarity of "
                "story is a notch below the other finalists.",
    },
    {
        "line": "To: Mom. From: the wrapping paper. He shook me first. "
                "He knows. Act surprised anyway.",
        "scores": (10, 8, 9, 10, 9),
        "note": "Finalist. Triple beat: the shake, the knowledge, the "
                "performance everyone must now give. Warm, visual, "
                "and it is literally written on a gift.",
    },
    {
        "line": "To: Santa. From: the chimney. I've seen things. Mostly "
                "you, backwards, at 2 a.m.",
        "scores": (10, 8, 8, 10, 9),
        "note": "'Backwards, at 2 a.m.' is specific and visual; the "
                "chimney-as-witness frame is fresher than the "
                "naughty list but the laugh is one beat deep.",
    },
    {
        "line": "To: Mom. From: the advent calendar. He ate December 9-24 "
                "on the 3rd. The 25th, he says, is 'for pacing.'",
        "scores": (10, 9, 9, 10, 9),
        "note": "Finalist. A familiar gift reports a crime in exact "
                "dates: sixteen doors in one day, then the culprit's "
                "own excuse as the second beat. Specific numbers, "
                "implied kid, mother as judge -- a whole story the "
                "reader wants told, in tag form.",
    },
]

assert len(CANDIDATES) == 20

# ----------------------------------------------------------------------
# Pairwise elimination, judged criterion by criterion in brief order.
# ----------------------------------------------------------------------

PAIRWISE = [
    ("socks backup gift", "smoke alarm turkey", "smoke alarm turkey",
     "Originality: socks are the saturated cluster; the alarm as "
     "fellow sufferer is fresher."),
    ("naughty list promoted", "chimney backwards", "chimney backwards",
     "Originality: the list is stock, the chimney's 2 a.m. view is not."),
    ("sweater photo", "wrapping paper shook", "wrapping paper shook",
     "Twist: both warm winces, but the paper adds a performance "
     "everyone must now give -- a second beat."),
    ("glitter forever", "leftovers government", "leftovers government",
     "Originality: glitter-forever is travelled; a ham presidency "
     "is not."),
    ("cat empty box", "dog ham grudge", "dog ham grudge",
     "Originality: cat-and-box is the most recycled pet joke; the "
     "ham testifying is a new voice."),
    ("reindeer union", "carrot teeth", "carrot teeth",
     "Twist: union weekends are a known frame; the carrot's teeth "
     "reframe a sweet ritual in one word."),
    ("cookies oatmeal raisin", "fruitcake will", "fruitcake will",
     "Twist: both specific; the inheritance claim raises stakes "
     "past a borrowed movie phrase."),
    ("grandma mute", "instruction manual screws", "grandma mute",
     "Twist: since-Thanksgiving is an escalation; the manual only "
     "complains."),
    ("smoke alarm turkey", "eggnog couch notes", "eggnog couch notes",
     "Twist: gentle recognition loses to wince plus curiosity -- "
     "the reader wants to know what Uncle Ray said."),
    ("chimney backwards", "elf moved you", "elf moved you",
     "Twist: a witness is funny, a threat is funnier; 'sleep "
     "tight' beats '2 a.m.' as a last beat."),
    ("leftovers government", "advent calendar pacing",
     "advent calendar pacing",
     "Tag: both absurd, but the calendar is a gift reporting to "
     "Mom in exact dates; leftovers strain the under-the-tree frame."),
    ("dog ham grudge", "christmas lights greg", "christmas lights greg",
     "Originality: the dead bulb naming himself is the strangest "
     "image in the field, which the title asks for."),
    ("fruitcake will", "wrapping paper shook", "wrapping paper shook",
     "Twist: the will is one escalation; shake-know-perform is "
     "three beats and warmer."),
    ("carrot teeth", "eggnog couch notes", "eggnog couch notes",
     "Twist: cute loses to wince; the couch's notes promise a "
     "story, the carrot only a moment."),
    ("grandma mute", "elf moved you", "elf moved you",
     "Originality: mute jokes are common currency; the watched "
     "moving the watcher is the fresher reversal."),
    ("christmas lights greg", "eggnog couch notes",
     "eggnog couch notes",
     "Clarity: Greg is more original, but pure absurdity tells no "
     "story; the eggnog makes the reader ask what happened, which "
     "criterion 3 names outright."),
    ("wrapping paper shook", "elf moved you", "wrapping paper shook",
     "Originality: elf-revenge is a growing trope in a 2,523-entry "
     "field; the paper reporting the shake is the rarer witness."),
    ("eggnog couch notes", "advent calendar pacing",
     "advent calendar pacing",
     "Originality and twist together: both promise a story, but "
     "the calendar's exact dates (9-24, on the 3rd) plus the "
     "culprit's own excuse stack specificity on top of curiosity, "
     "and it is a gift tag in the most literal sense."),
    ("wrapping paper shook", "advent calendar pacing",
     "advent calendar pacing",
     "Twist: shake-know-perform is warm and complete; the calendar "
     "adds numbers a reader can picture door by door and a final "
     "word -- 'pacing' -- that characterises the culprit. The "
     "familiar gift seen in a surprising new way is the brief's "
     "own phrase, and the calendar is that gift."),
]

# ----------------------------------------------------------------------
# Finalist polish: variants tried, and why the kept wording won.
# ----------------------------------------------------------------------

FINALIST_POLISH = {
    "advent calendar pacing": [
        ("To: Mom. From: the advent calendar. He ate December 9 "
         "through 24 on the 3rd.",
         "Strong but one beat: the crime without the culprit's voice."),
        ("To: Mom. From: the advent calendar. Your son ate December "
         "9-24 on the 3rd. The 25th, he says, is 'for pacing.'",
         "Rejected: 'your son' spends characters stating what Mom "
         "already knows; 'he' is clearer as a tag, since tags are "
         "written for the one reader who knows exactly who 'he' is."),
        ("To: Mom. From: the advent calendar. He ate Dec 9-24 on "
         "the 3rd. He calls the 25th 'pacing.'",
         "Rejected: 'Dec' reads clipped on a handwritten tag and "
         "'he calls' is flatter than the quoted excuse."),
        ("To: Mom. From: the advent calendar. He ate December 9-24 "
         "on the 3rd. The 25th, he says, is 'for pacing.'",
         "Kept: exact dates do the picturing, the quote lets the "
         "culprit incriminate himself, and 'pacing' -- a word no "
         "child uses honestly -- detonates last."),
    ],
    "wrapping paper shook": [
        ("To: Mom. From: the wrapping paper. He shook me. He knows. "
         "Act surprised anyway.",
         "Rejected: 'first' is the detail that makes it a report "
         "filed before Christmas morning."),
        ("To: Mom. From: the wrapping paper. He shook me first. He "
         "knows. Act surprised anyway.",
         "Kept as finalist wording: three short beats, each worse "
         "than the last."),
    ],
    "eggnog couch notes": [
        ("To: Uncle Ray. From: the eggnog. You told us everything "
         "last night. The couch has notes.",
         "Rejected: 'last night' and 'has' are dead air; 'took' "
         "makes the couch an active witness."),
        ("To: Uncle Ray. From: the eggnog. You told us everything. "
         "The couch took notes.",
         "Kept as finalist wording."),
    ],
    "christmas lights greg": [
        ("To: Dad. From: the Christmas lights. One of us is out. "
         "Good luck finding me. I'm Greg.",
         "Rejected: 'finding me' explains what 'good luck' already "
         "implies; the confession 'it's me' is the turn."),
        ("To: Dad. From: the Christmas lights. One bulb is out. "
         "Good luck. It's me. I'm Greg.",
         "Kept as finalist wording."),
    ],
}

WINNER = (
    "To: Mom. From: the advent calendar. He ate December 9-24 "
    "on the 3rd. The 25th, he says, is 'for pacing.'"
)

# ----------------------------------------------------------------------
# Weighted audit: originality and twist carry the brief (criteria 2-3),
# clarity next, brevity last, tag as pass/fail gate in front. The
# winner must top the audit as well as the pairwise bracket.
# ----------------------------------------------------------------------

CRITERION_WEIGHTS = (0, 4, 4, 2, 1)  # tag, original, twist, clear, brief


def weighted_score(candidate):
    return sum(
        score * weight
        for score, weight in zip(candidate["scores"], CRITERION_WEIGHTS)
    )


def audit_winner():
    ranked = sorted(CANDIDATES, key=weighted_score, reverse=True)
    assert ranked[0]["line"] == WINNER, ranked[0]["line"]
    # Tag form: unmistakably one gift tag, criterion 1.
    assert WINNER.startswith("To: Mom. From: ")
    # Punch word last.
    assert WINNER.rstrip(".'\"").endswith("pacing")
    # Specificity: exact dates are the picture; remove them and the
    # joke collapses, which is the learning-notes test for detail.
    assert "December 9-24" in WINNER and "3rd" in WINNER
    # Brevity: inside the gate with room to spare, no padding.
    assert len(WINNER) <= 110
    return [(c["line"], weighted_score(c)) for c in ranked[:5]]


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1-120 characters, not blank."""
    assert isinstance(text, str)
    assert 1 <= len(text) <= 120, f"length {len(text)} outside 1..120"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text and "\r" not in text, "must be one tag"
    text.encode("utf-8")
    return True


def main():
    for candidate in CANDIDATES:
        check_gate(candidate["line"])
    for variants in FINALIST_POLISH.values():
        for line, _reason in variants:
            check_gate(line)
    check_gate(WINNER)
    for line, score in audit_winner():
        print(f"finalist audit {score}: {line}")

    import os

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as handle:
            handle.write(WINNER)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as handle:
            handle.write(WINNER)

    print(f"wrote {len(WINNER)} chars to {out_path}")
    print(WINNER)


if __name__ == "__main__":
    main()
