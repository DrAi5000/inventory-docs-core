def is_in_stock(stock: dict, sku: str) -> bool:
  return stock.get(sku, 0) > 0

def deduct_stock(stock: dict, sku: str, qty: int) -> int:
  current = stock.get(sku, 0)
  if qty > current:
    raise ValueError("Insufficient stock")
  stock[sku] = current - qty
  return stock[sku]
