print("********************************")
def greet(name):
    return "Hello,"+ name + "!"
print(greet("Anna"))


def user_info(name, age, city="London" ):
    d = {
        "name" : name,
        "age": age,
        "city": city
    }
    return d


print(user_info("Anna", 25, "London"))
print(user_info(city="London", name = "HAnna", age = 25))
print(user_info("Anna", 25))

def calculate_price(price, discount=0):
    if discount > 100 or discount < 0:
        return None
    return price * (100 - discount)/100

print(calculate_price(1000, 20))
print(calculate_price(500))
print(calculate_price(200, 50))

def create_product(name, price, category="General"):
    dt = {
        "name": name,
        "price": price,
        "category": category
    }
    return dt
print(create_product("tea", 5, "drinks"))
print(create_product(name ="tea", category = "drinks", price = 5))
print(create_product("tea", 5))


def find_max(a, b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    elif c > a and c > b:
        return c
    elif a == b and a > c:
        return a
    elif a == c and a > b:
        return c
print(find_max(10, 25, 15))
print(find_max(50, 20, 30))
print(find_max(7, 7, 3))
print(find_max(-5, -2, -10))   