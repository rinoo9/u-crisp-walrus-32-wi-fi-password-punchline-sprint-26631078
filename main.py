"""Wi-Fi Password Punchline Sprint -- one-line entry.

Writes a single joke line (91 characters) to /output/entry.txt.
Pure standard library, deterministic: the same bytes on every run.
No network access, no imports beyond the standard library, no input read.
"""

LINE = "Our guest network password is 'password123' \u2014 the router reset itself out of embarrassment."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
