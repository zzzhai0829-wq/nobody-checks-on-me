import os

# Final complaint: Kevin the starter gets a welfare check, the
# gas-station sushi (and the fridge keeping it) gets none.
# 133 characters, within the 139-character gate.
COMPLAINT = (
    "It's 2 AM: you ask if Kevin the sourdough starter is alive, "
    "but I've kept your gas-station sushi since March and nobody "
    "checks on me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(COMPLAINT)


if __name__ == "__main__":
    main()
