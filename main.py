"""Write the cat's one-line review of its human to /output/entry.txt."""

import os

# Candidates considered (cat voice first, then comic timing,
# originality, and economy of words):
# 1. He pays a therapist to tell him what I've said from atop the
#    fridge for years: quit the job, marry the girl, and buy the
#    good tuna.
# 2. No savings, no sleep, a job he cries about in the shower, and
#    a girlfriend who calls me 'the other woman'; I shall outlive
#    him and inherit the sofa.
# 3. Career: absent all day. Money: a cat tree facing a wall.
#    Love life: she asked him to choose and he hesitated -- I have
#    marked his pillow accordingly.
# Chosen: the nine-lives contrast is a verdict only a cat can give,
# napping states its priorities, and one breath covers his hours
# (email at midnight), his money (overpaying rent), and his love
# life, ending on the insult a cat would never forgive: 'it'.
ENTRY = (
    "I have nine lives and nap through most of them; he has one and "
    "spends it answering email at midnight, overpaying rent, and "
    "dating a woman who calls me 'it'."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    assert ENTRY.strip()
    assert "\n" not in ENTRY  # one line, as the bounty asks
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
