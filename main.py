import os

LINE = (
    "Your session has expired, please log in again — yes, the form you just finished, "
    "no, we didn't save a draft, yes, we're sorry in the same font."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
