import unittest

from module_C.edit_distance import (
    normalize_address,
    levenshtein_distance,
    levenshtein_alignment,
    find_duplicate_addresses,
    load_addresses_from_csv,
)


class TestEditDistance(unittest.TestCase):

    def test_identical_strings(self):
        self.assertEqual(
            levenshtein_distance("hello", "hello"),
            0
        )

    def test_substitution(self):
        self.assertEqual(
            levenshtein_distance("cat", "cut"),
            1
        )

    def test_insertion(self):
        self.assertEqual(
            levenshtein_distance("cat", "cart"),
            1
        )

    def test_deletion(self):
        self.assertEqual(
            levenshtein_distance("cart", "cat"),
            1
        )

    def test_empty_strings(self):
        self.assertEqual(
            levenshtein_distance("", "hello"),
            5
        )

    def test_normalization(self):
        self.assertEqual(
            normalize_address("  RUE  DIDOUCHE-MOURAD! "),
            "rue didouche mourad"
        )

    def test_alignment(self):
        distance, alignment = levenshtein_alignment(
            "cat", "cut"
        )

        self.assertEqual(distance, 1)
        self.assertEqual(len(alignment), 3)

    def test_duplicate_detection(self):
        addresses = [
            "12 Rue Didouche Mourad",
            "12 rue didouche mourad",
            "45 Avenue Ali Khodja"
        ]

        duplicates = find_duplicate_addresses(
            addresses, threshold=2
        )

        self.assertTrue(len(duplicates) >= 1)
