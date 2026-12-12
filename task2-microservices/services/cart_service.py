def add_item(cart, item, quantity):
    #Makes sure that quantity is greater than 0
    if quantity <= 0 :
        return {"error": "Quantity must be greater than 0."}
    #If greater than 0, adds the item to the cart
    cart.append({"item": item, "quantity": quantity})
    return {"message": f"Added {quantity} {item}(s) to the cart."}