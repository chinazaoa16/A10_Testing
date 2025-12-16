class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_item(self, item_name: str, price: float, quantity: int = 1):
        if quantity <= 0 or price <= 0:
            raise ValueError("Quantity and price must be positive.")
        if item_name in self.items:
            self.items[item_name]['quantity'] += quantity
        else:
            self.items[item_name] = {'price': price, 'quantity': quantity}

    def remove_item(self, item_name: str):
        if item_name not in self.items:
            raise KeyError(f"{item_name} not found in the cart.")
        del self.items[item_name]

    def total_cost(self) -> float:
        return sum(item['price'] * item['quantity'] for item in self.items.values())

    def clear_cart(self):
        self.items.clear()
