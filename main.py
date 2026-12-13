"""A one-sentence product review of being human."""

from pathlib import Path

REVIEW = (
    "Truly stunning graphics and irresistible snacks, but my back creaks "
    "theatrically, knees forecast rain, sleep needs constant recharging, "
    "and comfort is sold separately: two stars."
)


def main() -> None:
    # Gate first: length, word count, one sentence, star-rating ending.
    words = REVIEW.split()
    assert 1 <= len(REVIEW) <= 180, f"review is {len(REVIEW)} characters"
    assert len(words) <= 25, f"review has {len(words)} words"
    assert REVIEW.endswith("two stars.")
    assert REVIEW.count(".") == 1
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(REVIEW + "\n", encoding="utf-8")
    print(REVIEW)


if __name__ == "__main__":
    main()
