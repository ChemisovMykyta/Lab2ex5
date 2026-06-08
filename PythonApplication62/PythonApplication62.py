from abc import ABC, abstractmethod

class DiscountStrategy(ABC):
    @abstractmethod
    def calculate_discount(self, total_amount: float) -> float:
        pass


class RegularCustomerStrategy(DiscountStrategy):
    def calculate_discount(self, total_amount: float) -> float:
        return round(total_amount * 0.05, 2)


class VIPCustomerStrategy(DiscountStrategy):
    def calculate_discount(self, total_amount: float) -> float:
        return round(total_amount * 0.18, 2)


class ShoppingCart:
    def __init__(self, strategy: DiscountStrategy):
        self._strategy = strategy
        self._items_total = 0.0

    def set_strategy(self, strategy: DiscountStrategy):
        self._strategy = strategy

    def add_amount(self, amount: float):
        self._items_total += amount

    def checkout(self) -> float:
        discount = self._strategy.calculate_discount(self._items_total)
        final_price = self._items_total - discount
        print(f"Initial Total: {self._items_total} UAH")
        print(f"Applied Discount: {discount} UAH")
        print(f"Final Price to Pay: {final_price} UAH")
        return final_price


class SuperSaleStrategy(DiscountStrategy):
    def calculate_discount(self, total_amount: float) -> float:
        if total_amount > 1000:
            return round(total_amount * 0.50, 2)
        return round(total_amount * 0.18, 2)


def main():
    print("--- Behavioral Pattern: Strategy (Variant 18) ---\n")

    print("1. Scenario with Regular Customer (5% Discount):")
    cart = ShoppingCart(strategy=RegularCustomerStrategy())
    cart.add_amount(1500.0)
    cart.checkout()
    print()

    print("2. Scenario with VIP Customer (18% Discount - Variant 18):")
    cart.set_strategy(VIPCustomerStrategy())
    cart.checkout()
    print()

    print("3. Demonstrating Extensibility (Adding SuperSaleStrategy without modifying old code):")
    cart.set_strategy(SuperSaleStrategy())
    cart.checkout()


if __name__ == "__main__":
    main()

