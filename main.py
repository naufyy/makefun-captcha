"""Funniest CAPTCHA One-Liner.

Writes the winning CAPTCHA line to /output/entry.txt.
The machine speaks to the human, polite and suspicious, and the
sting lands on the one traffic light the human misses.
"""

from pathlib import Path

TEXT = "Click every traffic light. Miss one and I will tell the other robots you blinked."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(TEXT, encoding="utf-8")
