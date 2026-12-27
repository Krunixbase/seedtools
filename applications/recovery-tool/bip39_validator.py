from bip39_wordlist import load_bip39_wordlist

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

VALID_BIP39_WORDS = set(load_bip39_wordlist())


def validate_word_count(words):
    """
    Validate BIP39 mnemonic length.
    """

    return len(words) in VALID_WORD_COUNTS


def validate_mnemonic(words):
    """
    Basic mnemonic validation.
    """
    wordlist_validation = validate_wordlist(words)

    checksum_validation = validate_checksum(words)

    checksum_reason = checksum_validation["reason"]

    return {
        "word_count": len(words),
        "valid_word_count": validate_word_count(words),
        "valid_wordlist": wordlist_validation["valid"],
        "invalid_words": wordlist_validation["invalid_words"],
        "checksum_valid": checksum_validation["checksum_valid"],
        "checksum_supported": checksum_validation["checksum_supported"],
        "checksum_reason": checksum_validation["reason"],
    }


def get_supported_lengths():
    """
    Return supported BIP39 mnemonic lengths.
    """

    return sorted(VALID_WORD_COUNTS)


def get_supported_words():
    """
    Return supported BIP39 wordlist.
    """

    return sorted(VALID_BIP39_WORDS)


def validate_wordlist(words):
    """
    Validate words against BIP39 wordlist.
    """
    invalid_words = []

    for word in words:
        if not validate_word(word):
            invalid_words.append(word)

    return {"valid": len(invalid_words) == 0, "invalid_words": invalid_words}


def validate_checksum(words):
    """
    Placeholder for checksum validation.
    """
    return {
        "implemented": False,
        "checksum_valid": False,
        "checksum_supported": len(words) in VALID_WORD_COUNTS,
        "reason": "Checksum validation not implemented yet",
    }


def validate_word(word):
    """
    Validate a single BIP39 word.
    """

    return word in VALID_BIP39_WORDS


def get_word_info(word):
    """
    Return information about a BIP39 word.
    """

    return {"word": word, "exists": validate_word(word)}


def get_validation_summary(words):
    """
    Return validation summary.
    """

    validation = validate_mnemonic(words)

    return {
        "word_count": validation["word_count"],
        "valid_word_count": validation["valid_word_count"],
        "valid_wordlist": validation["valid_wordlist"],
        "checksum_valid": validation["checksum_valid"],
    }


def get_mnemonic_info(words):
    """
    Return detailed information about a BIP39 mnemonic.
    """

    validation = validate_mnemonic(words)

    return {
        "word_count": validation["word_count"],
        "valid_word_count": validation["valid_word_count"],
        "valid_wordlist": validation["valid_wordlist"],
        "invalid_words": validation["invalid_words"],
        "checksum_valid": validation["checksum_valid"],
        "checksum_supported": validation["checksum_supported"],
        "checksum_reason": validation["checksum_reason"],
    }


def get_invalid_words(words):
    """
    Return invalid mnemonic words.
    """

    return [word for word in words if not validate_word(word)]
