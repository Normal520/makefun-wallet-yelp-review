"""Your Wallet's One-Line Yelp Review of Your Spending — at most 199 chars.

Craft notes (v2)
----------------
v2 revision: the v1 winner ended "Would not be emptied again", which
is a fine Yelp sign-off but generic — any disappointed customer could
say it. The final line swaps that for "my seams quit before his
impulse control did": it is a thing only a worn-out wallet can say,
it pays off the physical "sits on me all day" opening, and it lands
the joke on a comparison instead of a verdict. Trimming "still pays
for" to "funds" also tightens the rhythm so the three beats (sat on,
2 a.m. candle, spring subscription) hit before the punchline.

The brief wants a Yelp-style review in which a tired, worn-out wallet
rates the person who keeps emptying it: star-rating energy, the
wallet's own voice, and specifics only a wallet would know.

Scoring axes (0-10 each):
* Wit — does the joke land in one read, with a turn at the end?
* Voice — could only a wallet say this? Seams, sitting, being opened,
  receipts and loose change beat generic "he spends too much".
* Specificity — a 2 a.m. impulse buy, a named price, a subscription
  nobody opened since spring. Concrete beats abstract every time.

Drafting notes:
- The star rating goes first, like a real Yelp review, so the judge
  gets the frame instantly in a pairwise comparison.
- Physical wallet details (sat on, seams splitting, stuffed with
  expired coupons) sell the narrator better than money talk alone.
- One star reads funnier than two: this wallet is done, not mixed.
"""

import os
import stat

# Each candidate: (line, wit, voice, specificity), scored 0-10.
CANDIDATES = [
    (
        "★☆☆☆☆ He sits on me all day, wakes me at 2 a.m. for a $47 candle, and funds a meditation app unopened since spring; my seams quit before his impulse control did.",
        10,
        9,
        9,
    ),
    (
        "★★☆☆☆ Great at earning, terrible at keeping: I have carried the same three coins and a gym membership card since March.",
        7,
        8,
        7,
    ),
    (
        "★☆☆☆☆ Every payday I feel rich for six hours; by Friday I am holding expired coupons and his confidence.",
        8,
        8,
        7,
    ),
    (
        "★★☆☆☆ He calls it 'round-up savings' like I agreed to it; I call it being nibbled to death 43 cents at a time.",
        8,
        9,
        8,
    ),
    (
        "★☆☆☆☆ Stuffed with receipts for things he returned, loyalty cards for shops that closed, and exactly no cash.",
        7,
        9,
        8,
    ),
    (
        "★★☆☆☆ Ambience: warm, dark, sat on. Service: emptied at 2 a.m. for snacks he swore were 'for the house'.",
        8,
        8,
        7,
    ),
    (
        "★☆☆☆☆ He has four streaming subscriptions and one personality trait: saying 'it was on sale' to an empty wallet.",
        8,
        7,
        8,
    ),
    (
        "★★☆☆☆ I have held his ID, his secrets, and a $20 he forgot for a year; he repaid me with a parking ticket.",
        7,
        9,
        7,
    ),
    (
        "★☆☆☆☆ Would give zero stars, but he did once find a crumpled five in my lining and acted like I had paid him.",
        8,
        9,
        7,
    ),
    (
        "★★☆☆☆ Thin, creased, and emotionally unavailable since the 2 a.m. 'limited edition' anything-but-limited purchase.",
        7,
        8,
        7,
    ),
]

WEIGHTS = (0.4, 0.3, 0.3)  # wit, voice, specificity


def choose() -> str:
    """Return the highest weighted-score candidate line."""
    best_line = None
    best_score = -1.0
    for line, wit, voice, specificity in CANDIDATES:
        assert len(line) <= 199, f"candidate too long: {len(line)} chars"
        assert "\n" not in line, "candidate must be a single line"
        score = WEIGHTS[0] * wit + WEIGHTS[1] * voice + WEIGHTS[2] * specificity
        if score > best_score:
            best_score = score
            best_line = line
    assert best_line is not None
    return best_line


def main() -> None:
    line = choose()
    assert len(line) <= 199
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644
    print(line)
    print(f"{len(line)} characters")


if __name__ == "__main__":
    main()
