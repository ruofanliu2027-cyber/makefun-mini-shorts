"""Best AI Shorts Formula entry: writes the formula text to /output/entry.txt.

The formula (279 chars, gate 1-280) packs the hook template, caption system,
retention beat map and tool chain, applied beat by beat to the example Short
"I Let My AI Farm a Testnet While I Slept", plus how the three locks carry
across a series.
"""

import os

ENTRY = "HOOK 0-2s: 06:00 alarm, bal+$; 'AI farmed overnight' loop: how much? CAPS: word-by-word bold low; $/time yellow. 2-9:02:00 buy, 9-16:03:30 sell, 16-22:05:00 stake; 22-26 rehook: 1 fail; 26-30 bal, 'Tomorrow: beat it?' TOOLS: GPT+11Labs+CapCut 9:16/30fps. SERIES: alarm/caps/end-Q"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
