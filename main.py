"""The umbrella's excuse for vanishing in the rain (at most 280 characters)."""

LINE = (
    "I didn't vanish. I saw the rain, remembered I have exactly one job, "
    "and panicked professionally. I'm under the bench. Send help, not rain."
)


def main() -> None:
    assert len(LINE) <= 280
    print(LINE)


if __name__ == "__main__":
    main()
