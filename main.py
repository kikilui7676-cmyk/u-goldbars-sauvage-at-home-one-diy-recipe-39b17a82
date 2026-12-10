import os
from pathlib import Path

ENTRY = (
    "SAUVAGE-INSPIRED DIY EDP (original, not Dior's formula) - 10 g, 20%\n"
    "Weigh (0.01 g scale) concentrate 2.00 g: Calabrian bergamot FCF 0.70 g; "
    "ambroxan 0.50 g; lavender oil 0.30 g; Sichuan pepper oil 0.20 g; "
    "star anise oil 0.06 g; vanilla absolute 0.24 g. "
    "Plus perfumer's alcohol 96% 8.00 g.\n"
    "Mix: put ambroxan+vanilla in a clean glass bottle with half the alcohol; "
    "warm in a 40C water bath, swirling until dissolved. Cool. "
    "Add lavender, Sichuan pepper, star anise, then bergamot last; "
    "top up with remaining alcohol. Cap, shake 1 minute.\n"
    "Macerate 2-4 weeks cool and dark, shaking daily for week 1. "
    "If cloudy, chill overnight and coffee-filter. "
    "Bottle in a sprayer, label with date; rest 48 hours. "
    "Final: 20% EDP by weight. Test on a blotter, spray 1-2 times: "
    "bright bergamot, pepper/anise over lavender, "
    "warm mineral ambroxan-vanilla drydown.\n"
    "Safety: patch-test 24 h; stop if irritated. "
    "Flammable - no flame/heat; keep from eyes, children, broken skin. "
    "May stain pale fabric."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
