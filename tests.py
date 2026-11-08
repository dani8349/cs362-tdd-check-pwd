# tests.py
import unittest
from check_pwd import check_pwd

class TestCheckPwd(unittest.TestCase):
    def test_empty_string(self):
        #testing that an empty string fails the length requirement
        self.assertFalse(check_pwd(""))

    def test_too_short(self):
        #testing that a password that is too short fails the length requirement
        self.assertFalse(check_pwd("Ab1!abc"))

    def test_too_long(self):
        #testing that a password that is too long passes the length requirement
        self.assertFalse(check_pwd("A" * 21 + "b1!"))

    def test_missing_lowercase(self):
        #testing that a password that is missing a lowercase letter fails the requirement
        self.assertFalse(check_pwd("ABCDEFGH1!"))

    def test_missing_uppercase(self):
        #testing that a password that is missing an uppercase letter fails the requirement
        self.assertFalse(check_pwd("abcdefgh1!"))

    def test_missing_digit(self):
        #testing that a password that is missing a digit fails the requirement
        self.assertFalse(check_pwd("Abcdefgh!"))

    def test_missing_valid_symbol(self):
        #testing that a password that is missing a valid symbol fails the requirement
        self.assertFalse(check_pwd("Abcdefgh1"))

    def test_valid_password(self):
        #testing that a valid password passes all requirements
        self.assertTrue(check_pwd("Abcdefg1!"))

if __name__ == '__main__':
    unittest.main()
