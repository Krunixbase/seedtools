from pathlib import Path
from bip39_validator import validate_mnemonic

WORDLIST_FILE = Path(__file__).resolve().parent / "wordlists" / "english.txt"

"""
SeedTools Mnemonic to Entropy

Recovery Engine - Mnemonic Analysis Foundation.
"""


def analyze_mnemonic(words):
    """
    Analyze mnemonic before entropy extraction.
    """

    validation = validate_mnemonic(words)

    return {
        "word_count": validation["word_count"],
        "valid_word_count": validation["valid_word_count"],
        "valid_wordlist": validation["valid_wordlist"],
        "invalid_words": validation["invalid_words"],
        "checksum_supported": validation["checksum_supported"],
        "checksum_valid": validation["checksum_valid"],
    }


def load_bip39_wordlist():
    """
    Load the English BIP39 wordlist.
    """
    with WORDLIST_FILE.open("r", encoding="utf-8") as file:
        words = [line.strip() for line in file]

    if len(words) != 2048 or len(set(words)) != 2048:
        raise ValueError("Invalid BIP39 wordlist.")

    return words


def get_word_index(word):
    """
    Return the zero-based index of a BIP39 word.
    """
    words = load_bip39_wordlist()

    try:
        return words.index(word)
    except ValueError:
        return None


def word_to_bits(word):
    """
    Convert a BIP39 word into its 11-bit representation.
    """
    index = get_word_index(word)

    if index is None:
        raise ValueError(f"Unknown BIP39 word: {word}")

    return format(index, "011b")


def mnemonic_to_bits(words):
    """
    Convert BIP39 mnemonic words into a bitstream.
    """
    return "".join(word_to_bits(word) for word in words)


def split_entropy_checksum(words):
    """
    Separate entropy bits from checksum bits.
    """
    if len(words) not in (12, 15, 18, 21, 24):
        raise ValueError("Invalid BIP39 word count.")

    bits = mnemonic_to_bits(words)

    checksum_length = len(bits) // 33

    entropy_bits = bits[:-checksum_length]
    checksum_bits = bits[-checksum_length:]

    return {
        "entropy_bits": entropy_bits,
        "checksum_bits": checksum_bits,
        "entropy_length": len(entropy_bits),
        "checksum_length": len(checksum_bits),
    }


def extract_entropy(words):
    """
    Extract entropy from BIP39 mnemonic words.
    """
    result = split_entropy_checksum(words)

    entropy_bits = result["entropy_bits"]

    entropy_bytes = int(entropy_bits, 2).to_bytes(
        len(entropy_bits) // 8, byteorder="big"
    )

    return {
        "entropy_hex": entropy_bytes.hex(),
        "entropy_bits": entropy_bits,
        "entropy_length": len(entropy_bits),
        "checksum_bits": result["checksum_bits"],
    }
