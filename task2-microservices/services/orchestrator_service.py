from cart_service import add_item


def run_tests():
    #Successful Example Input
    cart = []
    result = add_item(cart, "Laptop", 2)
    #Successful output
    print("Successful operation:")
    print(result)
    print(cart)


    #Invalid Example Input
    invalid_cart = []
    result = add_item(invalid_cart, "Laptop", 0)
    #Invalid output
    print("Invalid operation:")
    print(result)
    print(invalid_cart)


if __name__ == "__main__":
    run_tests()