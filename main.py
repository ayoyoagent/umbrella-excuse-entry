import os

# Umbrella's excuse, in its own voice: not lost, hiding from the wind
# that humiliated it in public. One line, 96 chars (gate 1-280).
LINE = (
    "I didn't vanish, I'm in witness protection — "
    "the wind turned me inside out in front of everyone."
)


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
