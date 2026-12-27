"""
SeedTools BIP39 Wordlist

Shared English BIP39 wordlist loader.
"""

from pathlib import Path


WORDLIST_FILE = Path(__file__).resolve().parent / "wordlists" / "english.txt"


def load_bip39_wordlist():
    """
    Load and validate the English BIP39 wordlist.
    """

    with WORDLIST_FILE.open("r", encoding="utf-8") as file:
        words = [line.strip() for line in file]

    if len(words) != 2048:
        raise ValueError("Invalid BIP39 wordlist length.")

    if len(set(words)) != 2048:
        raise ValueError("BIP39 wordlist contains duplicates.")

    return words
