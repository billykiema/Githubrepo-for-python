# Example demonstrating dictionary items()

product_prices = {
    "Nails": 200,
    "Hammer": 500,
    "wood": 1000
}

for item, price in product_prices.items():
    print(item, "costs", price)
