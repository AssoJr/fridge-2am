"""One-liner entry: The 2 AM Fridge Excuse.

Prints the entry line and, when the output directory is writable,
also saves it to /output/entry.txt for the bounty grader.
"""

LINE = "2 AM. I guarded the snacks. The leftovers unionized and ate them first."

# Brief limit: the excuse must stay under 15 words.
assert len(LINE.split()) < 15, "entry must be under 15 words"


def main() -> None:
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
