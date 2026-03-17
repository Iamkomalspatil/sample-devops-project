def calculate_discount(price, discount_percent):
    if price < 0 or discount_percent < 0:
        raise ValueError("Invalid input")

    discount = (price * discount_percent) / 100
    return price - discount


def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n/2) + 1):
        if n % i == 0:
            return False
    return True
