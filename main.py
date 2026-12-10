"""Forecast: one API marketplace takes 1M capped Lightning payments from AI agents."""

from os import environ
from pathlib import Path


ENTRY = (
    "I expect one API marketplace to take 1M Bitcoin Lightning payments from "
    "AI agents by end-2027: dollar-priced calls, capped wallets, no signup."
)


def main() -> None:
    if not (1 <= len(ENTRY) <= 200 and ENTRY == ENTRY.strip()
            and len(ENTRY.splitlines()) == 1):
        raise ValueError("Entry must be one trimmed line of 1 to 200 characters")
    payload = ENTRY.encode("utf-8")
    output_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
