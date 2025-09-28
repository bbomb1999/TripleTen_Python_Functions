def add (a, b):
    result = a + b

    return result

sum_result = add(1, 2)
print(sum_result)

def square(a):
    result = a * a

    return result

square_result = square(3)
print(square_result)

calories = {
   "Hamburger": 600,
   "Cheeseburger": 750,
   "Veggie Burger": 400,
   "Vegan Burger": 350,
   "Sweet Potatoes": 230,
   "Salad": 15,
   "Iced Tea": 70,
   "Lemonade": 90,
}

# Declaring a new function
def calories_counter(item_a, item_b, item_c):
    result = calories[item_a] + calories[item_b] + calories[item_c]
    return result

print(calories_counter("Hamburger", "Cheeseburger", "Lemonade"))


def get_price_of_cake_with_discount(cake_type):
    price = 10
    discount = {
        "chocolate" : 10,
        "carrot" : 20,
        "berry": 0
    }
    current_discount = discount[cake_type]/100
    price_with_discount = price - price*current_discount
    return price_with_discount

print("The chocolate cake costs", get_price_of_cake_with_discount("chocolate"))

def get_price_of_cake_with_discount(cake_type):
    price = 10
    discount = {
        "chocolate" : 10,
        "carrot" : 20,
        "berry": 0
    }
    # Discount on the selected cake
    current_discount = discount[cake_type]/100
    price_with_discount = price - price*current_discount
    return price_with_discount

print("The chocolate cake costs", get_price_of_cake_with_discount("chocolate"))
print("The carrot cake costs", get_price_of_cake_with_discount("carrot"))
print("The berry cake costs", get_price_of_cake_with_discount("berry"))