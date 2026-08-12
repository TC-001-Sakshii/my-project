class Order:
    def __init__(self, customer_name, items):
        self.customer_name = customer_name
        self.items = items

    def calculate_subtotal(self):
        subtotal = 0

        for item in self.items:
            subtotal += item["price"] * item["quantity"]

        return subtotal

    def apply_discount(self, discount_percent):
        subtotal = self.calculate_subtotal()

        if discount_percent < 0 or discount_percent > 100:
            raise ValueError("Invalid discount")

        discount = subtotal * discount_percent / 100

        return subtotal + discount

    def get_summary(self):
        return {
            "customer": self.customer_name,
            "subtotal": self.calculate_subtotal(),
            "total": self.apply_discount(10)
        }


def validate_customer(name, age):
    if not name.strip():
        return False

    if age < 18:
        return False

    return True


def calculate_order(items):
    order = Order("  ", items)

    return order.get_summary()

items = [
    {"name": "Laptop", "price": 50000, "quantity": 2},
    {"name": "Mouse", "price": 1000, "quantity": 3}
]

print(calculate_order(items))