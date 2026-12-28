import os

LINE = (
    "Sorry, I nodded at your message, the auctioneer sold me a "
    "400-dollar chair, and now you have to help me carry it home."
)


def main():
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
