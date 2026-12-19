"""Midnight dispatch from the softest witness in the bedroom."""

import os
from pathlib import Path


class PillowDispatch:
    """A single text, sent at the least flattering hour."""

    sender = "pillow"
    hour = "midnight"

    def compose(self) -> str:
        return (
            "U up? It's your pillow — six hours face-down and I still "
            "know your dreams better than your therapist does."
        )


def sanity_check(message: str) -> str:
    """Keep the text brief, single-line, and properly punctuated."""
    cleaned = " ".join(message.split())
    if not 1 <= len(cleaned) <= 140:
        raise ValueError("midnight text out of range")
    if not cleaned.endswith("."):
        raise ValueError("midnight text must end with a period")
    return cleaned


def deliver(message: str) -> Path:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(message, encoding="utf-8")
    return target


if __name__ == "__main__":
    outgoing = sanity_check(PillowDispatch().compose())
    deliver(outgoing)
