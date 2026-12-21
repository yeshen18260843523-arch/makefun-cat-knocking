"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

Cats never confess; they rebrand. Here the toppled vase becomes the
subject of a professional inspection, and the cat walks away with
the smug air of an auditor who has found exactly what they expected.
"""

from pathlib import Path

AUDIT_FINDING = (
    "I didn't knock it over — I was conducting a gravity audit, and frankly, "
    "your vase failed with flying colors."
)


class GravityAudit:
    """A tiny inspector that refuses to sign off on a flawed entry."""

    def __init__(self, finding):
        self.finding = finding

    def inspect(self):
        if "\n" in self.finding:
            raise SystemExit("audit finding spilled onto a second line")
        if len(self.finding) > 130 or len(self.finding) < 90:
            raise SystemExit(f"audit finding is {len(self.finding)} chars")
        if "gravity audit" not in self.finding:
            raise SystemExit("no audit, no excuse")
        # Distinctive guard: the vase, not the cat, must be the one
        # that failed, and the verdict needs its flourish at the end.
        if not self.finding.endswith("flying colors."):
            raise SystemExit("audit verdict must end in flying colors")
        if "your vase failed" not in self.finding:
            raise SystemExit("the vase takes the blame, never the cat")
        return self.finding


def stamp_the_report(finding):
    """Write the entry where the judge expects it, with a local fallback."""
    try:
        folder = Path("/output")
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(finding + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(finding + "\n", encoding="utf-8")


if __name__ == "__main__":
    stamp_the_report(GravityAudit(AUDIT_FINDING).inspect())
