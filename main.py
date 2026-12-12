"""Write a short letter to a friend after a first crypto mistake."""

from pathlib import Path

OPENING = (
    "Hey,\n\n"
    "Stop saying sorry to me. You did not waste my trust. You borrowed "
    "a stranger's certainty in that group chat, and loud turned out not "
    "to mean right. I have done the same, nodding along to words I could "
    "not have explained to anyone who asked.\n\n"
)

LESSON = (
    "That is the one lesson I kept: if I cannot say in my own plain "
    "words why I am buying, and what would make me leave, I am not "
    "ready to buy. Waiting is also a decision, and that one is yours.\n\n"
)

CLOSING = (
    "You are not behind, and you are not foolish. You are learning "
    "where your own judgment starts. Come by after work and tell me "
    "what you actually think now. That voice is worth hearing.\n\n"
    "Here, as always\n"
)

LETTER = OPENING + LESSON + CLOSING


def main() -> None:
    if not 1 <= len(LETTER) <= 700 or not LETTER.strip():
        raise ValueError("entry must be 1 to 700 characters, not only white space")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
