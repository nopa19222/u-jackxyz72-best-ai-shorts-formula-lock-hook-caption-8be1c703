"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes the one-line formula to /output/entry.txt (OUTPUT_DIR env, default /output).
Gate: UTF-8 text, 1-280 characters, not only whitespace.
"""

import os

LINE = (
    "HOOK 0-2s: alarm 06:00, text 'wallet moved overnight', "
    "voice 'I slept, my AI farmed' - loop: how much? "
    "CAPS: word-by-word, bold white, yellow $=gains, bottom. "
    "BEATS: 02:00/03:30/05:00 1 line; rehook fail 20s; "
    "balance pays loop 25s. "
    "TOOLS: CapCut+ElevenLabs; series: same hook"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"line is {len(text)} chars, gate is 1-280"
    assert text.strip(), "line must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
