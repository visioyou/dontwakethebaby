"""One-sentence excuse from the bus that drove past your stop."""

import os

ENTRY = "Sorry I rolled right past you, but after 43 minutes of screaming, the toddler in seat 7 finally fell asleep on his dad's shoulder and forty strangers mouthed 'please, no' at me in the mirror — congratulations, you were the peace offering."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
