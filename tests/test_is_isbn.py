#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""Tests for `is_isbn` package."""


import unittest

from is_isbn import is_isbn


class TestIs_isbn(unittest.TestCase):
    """Tests for `is_isbn` package."""

    def test_isbn_true(self):
        self.assertTrue(is_isbn.is_isbn('978-9941-445-51-4'))
        self.assertTrue(is_isbn.is_isbn('9789941478437'))
        self.assertTrue(is_isbn.is_isbn('9994055429'))
        self.assertTrue(is_isbn.is_isbn('978 9941 445 26 2'))
        self.assertTrue(is_isbn.is_isbn('  0-306-40615-2  '))

    def test_isbn_false(self):
        self.assertFalse(is_isbn.is_isbn('ინფორმაცია არ არის'))
        self.assertFalse(is_isbn.is_isbn('Some string set up to fail'))
        self.assertFalse(is_isbn.is_isbn('1512-1518'))
        self.assertFalse(is_isbn.is_isbn(''))
        self.assertFalse(is_isbn.is_isbn('1242$%...'))
        self.assertFalse(is_isbn.is_isbn('@#()||><.'))

    def test_isbn_10_x_check_digit(self):
        self.assertTrue(is_isbn.is_isbn('0-8044-2957-X'))
        self.assertTrue(is_isbn.is_isbn('080442957X'))
        self.assertTrue(is_isbn.is_isbn('080442957x'))

    def test_isbn_10_x_not_last_is_invalid(self):
        self.assertFalse(is_isbn.is_isbn('X804429570'))
        self.assertFalse(is_isbn.is_isbn('08044X2957'))

    def test_isbn_13_with_x_is_invalid(self):
        self.assertFalse(is_isbn.is_isbn('978030640615X'))

    def test_isbn_13_requires_978_or_979_prefix(self):
        self.assertTrue(is_isbn.is_isbn('978-0-306-40615-7'))
        self.assertTrue(is_isbn.is_isbn('979-10-90636-07-1'))
        # Valid EAN-13 checksum, but not an ISBN.
        self.assertFalse(is_isbn.is_isbn('4006381333931'))

    def test_bad_check_digit(self):
        self.assertFalse(is_isbn.is_isbn('9780306406158'))
        self.assertFalse(is_isbn.is_isbn('0306406153'))

    def test_non_ascii_digits_return_false(self):
        self.assertFalse(is_isbn.is_isbn('030640615\u00b2'))
        # '0306406152' written in Arabic-Indic digits.
        arabic_indic = ''.join(chr(0x0660 + int(d)) for d in '0306406152')
        self.assertFalse(is_isbn.is_isbn(arabic_indic))

    def test_non_string_input(self):
        self.assertFalse(is_isbn.is_isbn(None))
        self.assertFalse(is_isbn.is_isbn(12345))

    def test_junk_characters_are_rejected(self):
        self.assertFalse(is_isbn.is_isbn('97w8-994e1-44r5-51r-4e'))
        self.assertFalse(is_isbn.is_isbn('978.9941.445.26.2'))
        self.assertFalse(is_isbn.is_isbn('0306406152 (box set)'))
        self.assertFalse(is_isbn.is_isbn('0306406152 (paperback)'))
        self.assertFalse(is_isbn.is_isbn([0, 3, 0, 6, 4, 0, 6, 1, 5, 2]))

    def test_isbn_label_is_allowed(self):
        self.assertTrue(is_isbn.is_isbn('ISBN 0306406152'))
        self.assertTrue(is_isbn.is_isbn('ISBN: 978-0-306-40615-7'))
        self.assertTrue(is_isbn.is_isbn('isbn 0-8044-2957-X'))
        self.assertTrue(is_isbn.is_isbn('ISBN-10: 0-306-40615-2'))
        self.assertTrue(is_isbn.is_isbn('ISBN-13: 978-0-306-40615-7'))
        self.assertTrue(is_isbn.is_isbn('ISBN-13 9780306406157'))

    def test_isbn_label_must_match_length(self):
        self.assertFalse(is_isbn.is_isbn('ISBN-10: 978-0-306-40615-7'))
        self.assertFalse(is_isbn.is_isbn('ISBN-13: 0-306-40615-2'))

    def test_isbn_label_only_at_start(self):
        self.assertFalse(is_isbn.is_isbn('ISBN'))
        self.assertFalse(is_isbn.is_isbn('0306406152 ISBN'))
        self.assertFalse(is_isbn.is_isbn('ISBN ISBN 0306406152'))
        self.assertFalse(is_isbn.is_isbn('Book ISBN 0306406152'))
