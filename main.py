"""Your Wallet's One-Line Yelp Review of Your Spending.

A tired wallet rates its owner: the last $20, the January gym
memberships, and a 2 a.m. sneaker drop rebranded as investing.
Gate: /output/entry.txt, UTF-8, 1-199 characters, not only whitespace.
Revised: the wallet itself being the investment closes the review.
"""

import os

TEXT = "★★☆☆☆ He tips delivery drivers from my last $20, keeps three gym memberships for January, and calls the 2 a.m. sneaker drop 'an investment' — I am the investment."


def main() -> None:
    assert 1 <= len(TEXT) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
