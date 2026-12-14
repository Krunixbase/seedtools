"""
SeedTools BIP39 Validator

Recovery Engine Foundation
"""

VALID_WORD_COUNTS = {
    12,
    15,
    18,
    21,
    24,
}


def validate_word_count(words):
    """
    Validate BIP39 mnemonic length.
    """

    return len(words) in VALID_WORD_COUNTS


def validate_mnemonic(words):
    """
    Basic mnemonic validation.
    """

    return {
        "word_count": len(words),
        "valid_word_count": validate_word_count(words),
    }


def get_supported_lengths():
    """
    Return supported BIP39 lengths.
    """

    return sorted(VALID_WORD_COUNTS)

