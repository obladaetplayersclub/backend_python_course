from typing import Iterable
from models.product import Product

def extract_prices(products: Iterable[Product]) -> list[int]:
    return [p.price for p in products]
