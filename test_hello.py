import unittest
from hello import greet

class TestHello(unittest.TestCase):
    def test_greet(self) -> None:
        self.assertEqual(greet("you"), "Hey you!")

if __name__ == "__main__":
    unittest.main()
