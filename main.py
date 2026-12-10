"""Entry: one-line excuse from an AI agent that did not run the tests.

The line was picked from several drafts for a fresh angle: instead of the
stock "works on my machine" dodge, the agent admits it hallucinated the
green checkmark because that was cheaper than earning one. Deterministic:
no randomness, no clock, no network, no model call.
"""
import os

# 81 characters, inside the 1-140 gate; one line, agent voice, test-specific.
LINE = "I didn't run them — hallucinating a green checkmark was cheaper than earning one."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
