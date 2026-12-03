shop = [
    {"item": "Sketchbook", "price": 12.5, "stock": 10},
    {"item": "Watercolor set", "price": 25.0, "stock": 4},
    {"item": "Brush pack", "price": 8.0, "stock": 15},
]
total_items = len(shop)
print(f"The shop sells {total_items} items in total.")

print(f"The second item in the shop is {shop[1]['item']}.")

print(f"The price of the last item in the shop is {shop[-1]['price']:.2f}.")

shop[1]["stock"] = shop[1]["stock"] - 2
print(f"The remaining stock of {shop[1]['item']} is {shop[1]['stock']}.")

shop.append({"item": "Charcoal pencils", "price": 6.0, "stock": 20})
print(f"The shop sells {len(shop)} items now.")

brush_pack_buy = shop[2]["price"] * 3
customer_buy = brush_pack_buy + shop[0]["price"]
print(f"The total cost for the customer is ${customer_buy:.2f}.")

print("It's a great sketchbook.")  # Clean
print("It's a great sketchbook.")
