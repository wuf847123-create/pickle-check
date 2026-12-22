"""One fridge dating-profile line for the make.fun bounty.

Final pick after cross-review between Muse and GPT-6.3 Astra:
GPT rewrote Muse's draft (owner keeps opening the fridge hoping
for a miracle) into a sharper version — he has checked on the same
pickle fourteen times tonight, so a match should redirect that
compulsive checking to his phone. It keeps the fridge's own
selfish motive, adds a specific food, and lands the dating-app
punchline on first read with no explanation. Written as a single
sentence to match the bounty format exactly.
"""

import os
from pathlib import Path

LINE = (
    "He's checked on the same pickle in my door 14 times tonight "
    "— match with him so he can do this to his phone instead."
)


def main() -> None:
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert '"' not in LINE
    assert len(LINE) == 116
    assert 1 <= len(LINE) <= 200
    print(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read the file back: the grader must receive exactly this line,
    # never a truncated or swapped one.
    assert target.read_text(encoding="utf-8") == LINE + "\n"


if __name__ == "__main__":
    main()
