#!/usr/bin/env python3
"""Write a short kitchen-perfumery recipe inspired by Bleu de Chanel."""

import os

ENTRY = """Blue Kitchen, inspired by Bleu de Chanel (makes 50 g)
Top: lemon 2.0 g, mint 0.4 g (mint is strong, so keep it small). Heart: grapefruit 1.8 g, ginger 0.8 g. Base: cedarwood 2.2 g, sandalwood 1.8 g, incense 1.0 g. Oils total 10.0 g.
On a 0.1 g scale, weigh the base oils into a clean dark glass bottle, then the heart, then the top. Add 40.0 g perfumer's alcohol slowly, cap, and shake 30 seconds.
Macerate 14 days in a cool, dark cupboard, shaking gently each day for the first week. Rest 2 days and test on paper; if still sharp, wait one more week.
Safety: dab one drop inside your elbow and wait 24 hours. Do not use if it itches or reddens; keep off broken skin and out of strong sun after applying.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
