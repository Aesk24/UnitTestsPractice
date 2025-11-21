import unittest

class project3(unittest.TestCase):
    
    def symbol_valid(self):
        self.assertTrue(validate_symbol("APPL"))
        self.assertTrue(validate_symbol("GOOG"))

    def symbol_invalid(self):
        self.assertFalse(validate_symbol("appl"))
        self.assertFalse(validate_symbol("AAPL1"))
        self.assertFalse(validate_symbol("ABCDEFGH"))

    def chart_valid(self):
        self.assertTrue(validate_chart("1"))
        self.assertTrue(validate_chart("2"))

    def chart_invalid(self):
        self.assertFalse(validate_chart("0"))
        self.assertFalse(validate_chart("a"))
        self.assertFalse(validate_chart("3"))

    def valid_time(self):
        self.assertTrue(validate_time("1"))
        self.assertTrue(validate_time("4"))

    def invalid_time(self):
        self.assertFalse(validate_time("0"))
        self.assertFalse(validate_time("5"))

    def valid_date(self):
        self.assertTrue(validate_date("2025-11-20"))

    def invalid_date(self):
        self.assertFalse(validate_date("2025/11/20"))
        self.assertFalse(validate_date("2025-20-11"))
        self.assertFalse(validate_date("abcd-ef-gh"))

    if __name__ == '__main__':
        unittest.main()
    
