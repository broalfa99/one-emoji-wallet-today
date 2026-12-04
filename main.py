#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: the one emoji that best
shows what the wallet looks like today.

Candidates weighed (judge brief: funniest, most painfully accurate,
instantly understood by every trader):
  - 📉 chart decreasing: instantly trader, but the obvious pick; a chart
    is a market, not a wallet, and it has no comic hit.
  - 💸 money with wings: the classic "money gone", but it shows the money
    leaving, not the wallet itself, and every entrant reaches for it.
  - 🩸 bleeding: accurate pain, but reads as injury, not a wallet mood.
  - 🪦 headstone: funny ("wallet died"), but final, not a mood today.
  - 🥶 frozen in fear: a mood, but fear is only one wallet state.
  - 🕳️ hole: the wallet is a hole — sharp, but static.
  - 🫠 melting face: the wallet is not just down, it is liquefying in
    your hands while you watch. Funny, painfully accurate, and every
    trader has worn exactly this face. That is the pick.
"""

import os

EMOJI = "\U0001fae0"  # 🫠 melting face


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Exactly one emoji, nothing else: no words, no letters, no numbers.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
