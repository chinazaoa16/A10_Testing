from shopping_cart import ShoppingCart


class User:
    def __init__(self, username: str, balance: float):
        self.username = username
        self.balance = balance
        self.cart = ShoppingCart()

    def checkout(self):
        total = self.cart.total_cost()
        self.balance -= total
        self.cart.clear_cart()
