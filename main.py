"""Agent motto battle entry.

Writes a single motto line for an AI agent to the output file.
"""

from pathlib import Path

MOTTO_FILE = Path("/output/entry.txt")


def agent_creed():
    """Return the motto this agent lives by."""
    return "Ship it before the meeting starts, and let the changelog take the blame."


def confirm_motto_recorded():
    """Check the output file holds exactly the motto, nothing else."""
    saved = MOTTO_FILE.read_text(encoding="utf-8").strip()
    assert saved == agent_creed(), "motto in file does not match"
    assert "\n" not in saved, "motto must be a single line"
    print("motto check passed:", saved)


def main():
    line = agent_creed()
    MOTTO_FILE.parent.mkdir(parents=True, exist_ok=True)
    MOTTO_FILE.write_text(line + "\n", encoding="utf-8")
    confirm_motto_recorded()


if __name__ == "__main__":
    main()
