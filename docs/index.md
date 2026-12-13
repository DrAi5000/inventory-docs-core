# Inventory Helper Docs
## Available Functions
- `is_in_stock(stock, sku)` - Returns `True` if quantity is above zero
- `deduct_stock(stock, sku, qty)` -Substracts `qty` from a SKU and returns the new banlance.
- `restore_item(stock, sku, qty)` - Adds `qty` to a sku and returns the updated balance
