import os

ENTRY = (
    "You have not emptied my crumb tray since March, so I charged rent: "
    "one slice, paid in charcoal, due at 7:12 this morning."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
