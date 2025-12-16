import unittest
from shopping_cart import ShoppingCart
from user import User


class TestShoppingCart(unittest.TestCase):
    # Q1: Unit tests for ShoppingCart methods

    def setUp(self):
        self.cart = ShoppingCart()

    def test_add_item(self):
        self.cart.add_item("Apple", 1.5, 2)
        self.assertIn("Apple", self.cart.items)
        self.assertEqual(self.cart.items["Apple"]["quantity"], 2)

    def test_remove_item(self):
        self.cart.add_item("Milk", 3.0, 1)
        self.cart.remove_item("Milk")
        self.assertNotIn("Milk", self.cart.items)

    def test_total_cost(self):
        self.cart.add_item("Bread", 2.0, 2)   # 4
        self.cart.add_item("Butter", 4.0, 1)  # 4
        self.assertEqual(self.cart.total_cost(), 8.0)

    def test_clear_cart(self):
        self.cart.add_item("Juice", 3.0, 1)
        self.cart.clear_cart()
        self.assertEqual(len(self.cart.items), 0)


class TestUserShoppingCartIntegration(unittest.TestCase):
    # Q3: Integration test of User + ShoppingCart

    def test_checkout_success(self):
        user = User("chinaza", 20.0)
        user.cart.add_item("Book", 10.0, 1)
        user.cart.add_item("Pen", 2.0, 2)  # total = 14

        user.checkout()

        self.assertEqual(user.balance, 6.0)
        self.assertEqual(len(user.cart.items), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
