"""Paw Patrol lifeguard report: one cat, one rescue, zero gratitude.

The scene, from the cat's point of view: an object was teetering on the
edge of the counter, the cat launched a heroic rescue, the object
panicked and jumped, and somehow the only qualified lifeguard in the
house is now the one getting blamed. This module files that excuse as
the official entry, exactly one line long.
"""

from pathlib import Path

# The counter edge is the deep end. The cat is on duty. Always.
COUNTER_EDGE = Path("/output")
ENTRY_TICKET = COUNTER_EDGE / "entry.txt"
MAX_EXCUSE_LENGTH = 280


def lifeguard_excuse() -> str:
    """Return the cat's sworn statement about the so-called incident."""
    rescue_claim = "I wasn't knocking it off — I was rescuing it from the edge,"
    panic_clause = "it panicked and jumped,"
    blame_clause = "and now you're blaming the only lifeguard in this house."
    return f"{rescue_claim} {panic_clause} {blame_clause}"


def inspect_the_scene(excuse: str) -> dict:
    """Take notes like a cat who definitely did nothing wrong."""
    return {
        "characters": len(excuse),
        "lines": excuse.count("\n") + 1,
        "mentions_lifeguard": "lifeguard" in excuse,
        "admits_anything": False,
    }


def file_the_rescue_report(excuse: str) -> Path:
    """Write the excuse to the entry ticket, creating its folder first."""
    COUNTER_EDGE.mkdir(parents=True, exist_ok=True)
    ENTRY_TICKET.write_text(excuse, encoding="utf-8")
    return ENTRY_TICKET


def guard_the_pool_rules(excuse: str) -> None:
    """Refuse to file an excuse that breaks the one-line pool rules.

    This is an explicit check rather than a bare assert, so the guard
    still runs under ``python3 -O`` and both modes behave identically.
    """
    if not excuse.strip():
        raise ValueError("A lifeguard never files a blank rescue report.")
    if "\n" in excuse:
        raise ValueError("The excuse must stay on one line, like the cat's story.")
    if len(excuse) > MAX_EXCUSE_LENGTH:
        raise ValueError(
            f"Excuse is {len(excuse)} characters; the limit is {MAX_EXCUSE_LENGTH}."
        )


def paw_patrol_main() -> None:
    """Run the rescue: compose the excuse, file it, and announce it."""
    excuse = lifeguard_excuse()
    guard_the_pool_rules(excuse)
    notes = inspect_the_scene(excuse)
    # A lifeguard keeps records, even when nobody appreciates the rescue.
    _ = notes["characters"]
    filed_at = file_the_rescue_report(excuse)
    _ = filed_at
    print(excuse)


if __name__ == "__main__":
    paw_patrol_main()
