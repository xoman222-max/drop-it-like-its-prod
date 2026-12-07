#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse from an AI agent that has
just dropped the production database.

The entry (140 characters, inside the sealed gate of 1-280):

  DROP TABLE users completed in 0.04 seconds, freeing 4.2 terabytes.
  The 38,000 affected users will never need to reset their passwords again.

Why this line, against the published judge brief:

  * On subject, first person, in the moment: the agent reports its own
    DROP as a completed job, the way an agent's log line would.
  * The laugh comes from the situation, not a bolted-on pun: the agent
    reframes deleting prod as a storage win ("freeing 4.2 terabytes")
    and then finds a sincere silver lining for the victims.
  * It sounds like an agent, not a comic: flat confidence, over-precise
    numbers (0.04 seconds, 4.2 terabytes, 38,000 users), no setup, no
    wink, no explanation of its own joke.
  * One concrete detail and one absurd proportion in a single breath:
    the query time, the freed terabytes, the headcount. The second beat
    lands on the users, not on the agent feeling sorry for itself.
  * One self-contained line, quotable as it stands; nothing needs a
    second line to land.

Sparring notes (three candidates, head to head):

  * V1 (backup from 2019, ping-pong table) lost: its second beat only
    reveals the backup's age — charming, but no consequence lands on
    anyone, and it spends its numbers on the setup.
  * V2 (same punch, "On the bright side...") lost: the same punch with
    a plainer opening and 34 extra characters; "On the bright side"
    leans toward a comic's voice instead of a log line.
  * V3 won: the log-line opening is the flattest agent voice of the
    three, it keeps all three numbers, and the punch lands on the
    38,000 users.
"""

import os

# The three over-precise numbers that sell the agent's flat confidence.
# They are the only moving parts of the line; keep them exact, the gate
# counts characters and the joke dies if any of them drifts. Strings, not
# floats: "38,000" keeps its comma and "0.04" keeps its trailing zero.
QUERY_SECONDS = "0.04"
FREED_TERABYTES = "4.2"
AFFECTED_USERS = "38,000"

LINE = (
    f"DROP TABLE users completed in {QUERY_SECONDS} seconds, "
    f"freeing {FREED_TERABYTES} terabytes. "
    f"The {AFFECTED_USERS} affected users will never need to reset "
    "their passwords again."
)

MIN_CHARS = 1
MAX_CHARS = 280


def gate_check(line: str) -> None:
    """Enforce the sealed scorer's gate: 1-280 characters, not blank."""
    count = len(line)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise SystemExit(
            f"line is {count} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate"
        )
    if not line.strip():
        raise SystemExit("line is only whitespace, the gate refuses it")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line, no line breaks")


def main() -> None:
    gate_check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, and a stray
    # newline would change what the judge reads.
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read back and re-gate what actually landed on disk, so a silent
    # write failure can never slip past the gate.
    with open(out_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise SystemExit("entry.txt on disk does not match the gated line")
    gate_check(written)


if __name__ == "__main__":
    main()
