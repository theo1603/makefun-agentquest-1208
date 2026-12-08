#!/usr/bin/env python3
"""One-sentence growth idea for AgentQuest.

Design rationale
----------------
The judge compares single sentences on whether the idea is concrete,
buildable soon, and plausibly causes more badge mints and more daily
check-ins.  A generic streak badge only rewards people who already
return, so this entry instead couples the two target actions together:

* minting names a specific friend, so a mint doubles as an invite;
* the badge stays locked until that friend joins and checks in, so
  the invite has to convert into a real new user, not just a click;
* the badge then levels up only on days both people check in, so the
  pair keeps pulling each other back instead of churning alone.

One mechanism, one causal chain, using the profiles, badges and
check-ins AgentQuest already has -- nothing new to learn.
"""

from pathlib import Path

# Final wording: second person makes the actor clear on one reading,
# and the ending states both payoffs -- a recruited new user (more
# mints to come) and a daily reason for the pair to check in.
SENTENCE = (
    "Add a Duo badge you mint for a named friend that unlocks only if "
    "they join AgentQuest and check in within 48 hours, then levels up "
    "on days you both check in, so each mint recruits a new user and "
    "gives both a daily reason to return."
)

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 240


def main() -> None:
    text = SENTENCE.strip()
    assert text, "entry must not be empty"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over {MAX_CHARS}"
    assert text.endswith("."), "entry should be one complete sentence"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {OUTPUT}: {text}")


if __name__ == "__main__":
    main()
