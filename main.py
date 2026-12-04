import os

# Bitcoin price call for 21:00 WIB, 5 Dec 2026.
TEXT = (
    "BTC/USD at 21:00 WIB, 5 Dec 2026: $54,850. "
    "The quantum-warning crash flushed $2.64B in liquidations from $59.4k to a $50.8k low that held twice; "
    "leverage cleared, price bases near $52.5k, so a one-third retracement lands near $54.9k. "
    "Below $50.8k, this call is void."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
