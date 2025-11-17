from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, Set, List, Optional

@dataclass
class Product:
    sku: str
    name: str
    category: str
    quantity: int
    price: float

class InventoryIndex:
    def __init__(self) -> None:
        self._products: Dict[str, Product] = {}
        self._by_category: Dict[str, Set[str]] = {}

    def add_product(self, product: Product) -> None:
        if product.sku in self._products:
            raise ValueError(f"SKU {product.sku} already exists")
        self._products[product.sku] = product
        self._by_category.setdefault(product.category, set()).add(product.sku)

    def remove_product(self, sku: str) -> None:
        product = self._products.pop(sku, None)
        if product is None:
            return
        bucket = self._by_category.get(product.category)
        if bucket:
            bucket.discard(sku)
            if not bucket:
                del self._by_category[product.category]

    def update_quantity(self, sku: str, delta: int) -> None:
        if sku not in self._products:
            raise KeyError(f"SKU {sku} not found")
        p = self._products[sku]
        new_qty = p.quantity + delta
        if new_qty < 0:
            raise ValueError("Quantity cannot be negative")
        p.quantity = new_qty

    def find_by_sku(self, sku: str) -> Optional[Product]:
        return self._products.get(sku)

    def find_by_category(self, category: str) -> List[Product]:
        skus = self._by_category.get(category, set())
        return [self._products[s] for s in skus]

    def total_inventory_value(self) -> float:
        return sum(p.quantity * p.price for p in self._products.values())

def _demo_basic_operations():
    inv = InventoryIndex()
    p1 = Product("SKU001", "Mouse", "Electronics", 10, 19.99)
    p2 = Product("SKU002", "Keyboard", "Electronics", 5, 49.99)
    p3 = Product("SKU003", "Chair", "Furniture", 2, 149.99)

    inv.add_product(p1)
    inv.add_product(p2)
    inv.add_product(p3)

    assert inv.find_by_sku("SKU001") is p1
    assert len(inv.find_by_category("Electronics")) == 2

    inv.update_quantity("SKU001", -2)
    assert inv.find_by_sku("SKU001").quantity == 8

    inv.remove_product("SKU002")
    assert inv.find_by_sku("SKU002") is None

    print("Demo tests passed.")
    print("Total inventory value:", inv.total_inventory_value())

if __name__ == "__main__":
    _demo_basic_operations()
