"""
SeedTools Recovery Engine
BIP39 Entropy to Mnemonic Unit Tests

Day 21 - Recovery Validation
"""

import unittest

from entropy_mnemonic import entropy_to_mnemonic
from mnemonic_entropy import extract_entropy, analyze_mnemonic


class TestEntropyMnemonic(unittest.TestCase):
    def test_bip39_reference_vector(self):
        """
        Verify the 128-bit BIP39 reference vector.
        """

        entropy = "00" * 16

        expected = ["abandon"] * 11 + ["about"]

        result = entropy_to_mnemonic(entropy)

        self.assertEqual(result, expected)

    def test_valid_entropy_lengths(self):
        """
        Verify all supported BIP39 entropy lengths.
        """

        cases = {
            128: 12,
            160: 15,
            192: 18,
            224: 21,
            256: 24,
        }

        for entropy_length, expected_words in cases.items():
            with self.subTest(entropy_length=entropy_length):
                entropy = "00" * (entropy_length // 8)

                words = entropy_to_mnemonic(entropy)

                self.assertEqual(len(words), expected_words)

    def test_invalid_entropy_length(self):
        """
        Reject unsupported entropy lengths.
        """

        invalid_entropy = "00" * 15

        with self.assertRaises(ValueError):
            entropy_to_mnemonic(invalid_entropy)

    def test_invalid_hex(self):
        """
        Reject non-hexadecimal input.
        """

        invalid_entropy = "ZZ" * 16

        with self.assertRaises(ValueError):
            entropy_to_mnemonic(invalid_entropy)

    def test_entropy_reconstruction(self):
        """
        Verify entropy -> mnemonic -> entropy conversion.
        """

        for entropy_length in (128, 160, 192, 224, 256):
            with self.subTest(entropy_length=entropy_length):
                original_entropy = "00" * (entropy_length // 8)

                words = entropy_to_mnemonic(original_entropy)

                recovered = extract_entropy(words)

                self.assertEqual(
                    recovered["entropy_hex"],
                    original_entropy,
                )

    def test_mnemonic_analysis(self):
        """
        Verify basic BIP39 mnemonic analysis.
        """

        words = ["abandon"] * 11 + ["about"]

        result = analyze_mnemonic(words)

        self.assertEqual(result["word_count"], 12)

        self.assertTrue(result["valid_word_count"])

        self.assertTrue(result["valid_wordlist"])

        self.assertEqual(result["invalid_words"], [])

        self.assertTrue(result["checksum_supported"])

        self.assertFalse(result["checksum_valid"])


if __name__ == "__main__":
    unittest.main()
