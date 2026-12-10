"""Write the DIY fragrance recipe entry to entry.txt."""

import os
from pathlib import Path

ENTRY = """SAUVAGE AT HOME — original inspired-by DIY EDP, 30 g batch, 15% w/w
Materials (0.01 g scale): TOP Calabrian bergamot FCF oil 1.80 g; HEART lavender oil 0.90 g, Sichuan pepper oil 0.45 g, star anise oil 0.18 g; BASE ambroxan 0.90 g, vanilla absolute 0.27 g. Concentrate 4.50 g + perfumer's ethanol 96% 25.50 g. Amber glass bottle and spray.
Mix in order: 1) Ambroxan + vanilla in bottle with ~12 g ethanol; swirl in a warm (not hot) water bath until fully dissolved — ambroxan is slow, be patient. 2) Add lavender, Sichuan pepper, star anise; swirl. 3) Bergamot last, then remaining ethanol; cap, shake 1 minute.
Macerate sealed 3–4 weeks, cool and dark, shaking daily in week 1. Chill 24 hours, coffee-filter into the spray, rest 3 more days. Dilution: 4.50 g concentrate in 30 g total = 15% EDP — sparkling bergamot, peppery lavender-anise heart, dry mineral ambroxan softened by vanilla.
Safety first: patch-test inner elbow and wait 24 hours; stop if irritated. Ethanol is flammable: ventilate, no flames or sparks, never heat over fire. Keep from eyes, children and pets. FCF bergamot lowers phototoxicity risk; still avoid sun on sprayed skin. Label ingredients/date; store cool, dark, upright.
"""

def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
