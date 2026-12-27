import hashlib
from mnemonic_entropy import load_bip39_wordlist

"""
SeedTools Entropy to Mnemonic

Recovery Engine - Entropy Reconstruction.
"""

VALID_ENTROPY_LENGTHS = {
    128,
    160,
    192,
    224,
    256,
}


def entropy_hex_to_bits(entropy_hex):
    """
    Convert hexadecimal entropy to a binary string.
    """

    entropy_bytes = bytes.fromhex(entropy_hex)

    entropy_length = len(entropy_bytes) * 8

    if entropy_length not in VALID_ENTROPY_LENGTHS:
        raise ValueError("Invalid BIP39 entropy length.")

    return "".join(format(byte, "08b") for byte in entropy_bytes)


def calculate_checksum(entropy_hex):
    """
    Calculate BIP39 checksum bits from entropy.
    """

    entropy_bytes = bytes.fromhex(entropy_hex)

    entropy_length = len(entropy_bytes) * 8

    if entropy_length not in VALID_ENTROPY_LENGTHS:
        raise ValueError("Invalid BIP39 entropy length.")

    checksum_length = entropy_length // 32

    digest = hashlib.sha256(entropy_bytes).digest()

    checksum_bits = "".join(format(byte, "08b") for byte in digest)[:checksum_length]

    return checksum_bits


def entropy_with_checksum(entropy_hex):
    """
    Combine BIP39 entropy and checksum bits.
    """

    entropy_bits = entropy_hex_to_bits(entropy_hex)
    checksum_bits = calculate_checksum(entropy_hex)

    return entropy_bits + checksum_bits


def bits_to_indices(bits):
    """
    Convert BIP39 bitstream into 11-bit word indices.
    """

    if len(bits) % 11 != 0:
        raise ValueError("Invalid BIP39 bitstream length.")

    return [int(bits[i : i + 11], 2) for i in range(0, len(bits), 11)]


def indices_to_words(indices):
    """
    Convert BIP39 word indices into mnemonic words.
    """

    wordlist = load_bip39_wordlist()

    return [wordlist[index] for index in indices]


def entropy_to_mnemonic(entropy_hex):
    """
    Convert BIP39 entropy into mnemonic words.
    """

    bits = entropy_with_checksum(entropy_hex)

    indices = bits_to_indices(bits)

    words = indices_to_words(indices)

    return words
