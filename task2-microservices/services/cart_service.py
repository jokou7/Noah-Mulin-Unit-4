def add_item(cart, item, quantity):
    if quantity < 0 :
        return {"error": "Quantity must be greater than zero."}
    cart.append({"item": item, "quantity": quantity})
    return {"message": f"Added {quantity} {item}(s) to the cart."}