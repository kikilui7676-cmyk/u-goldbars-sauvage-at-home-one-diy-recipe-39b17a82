import os

HEAD = "Sauvage-inspired DIY EDP, 30ml at 18%: concentrate 5.40ml + perfumer's alcohol 24.60ml. "
TOP = "TOP: bergamot FCF 1.62ml (30% of concentrate). "
HEART = "HEART: lavender 0.81ml (15%), Sichuan pepper 0.27ml (5%), star anise 0.27ml (5%). "
BASE = "BASE: ambroxan 10% in DPG 1.89ml (35%), vanilla absolute 10% 0.54ml (10%). "
METHOD = (
    "Method: in a clean glass vial add base, then heart, then top; swirl 30 seconds, "
    "cap, rest concentrate 48h in darkness. Add alcohol in 3 pours, swirling 10 seconds "
    "each; transfer to amber spray bottle. "
)
MACERATE = (
    "Macerate 4 weeks at 18-22°C away from light: shake gently daily in week 1, then "
    "twice weekly. Rest 48h, coffee-filter only if cloudy, then rest 24h before first spray. "
    "Expect bright bergamot, peppery lavender-anise heart, dry ambroxan-vanilla trail. "
)
SAFETY = (
    "Safety: use FCF bergamot only; wear gloves, ventilate, no flames—alcohol is flammable. "
    "Patch-test 1 spray on inner elbow and wait 24h; stop if irritated. "
    "Store upright, cool and dark, away from children; external use only."
)


def build_entry():
    return HEAD + TOP + HEART + BASE + METHOD + MACERATE + SAFETY


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
