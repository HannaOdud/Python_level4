print("********************************")
def calculate_sum(*args):
    tot = 0
    for num in args:
        tot += num
    return tot
print(calculate_sum(5, 10, 15))  # 30
print(calculate_sum(2, 4))       # 6
print(calculate_sum(100))        # 100

print("********************************")
def find_min(*args):
    min_n = float("inf")
    for num in args:
        if num < min_n:
            min_n = num
    return min_n
print(find_min(10, 5, 20, 3))  # 3
print(find_min(8, 2, 6))       # 2

print("********************************")
def user_info(**kwargs):
    return kwargs
print(user_info(name="Anna", age=25, city="London"))
print(user_info(name="John", country="UK"))

print("********************************")
def calculate_average(*args):
    if len(args) == 0:
        return 0
    tot = 0
    for num in args:
        tot += num
    res = tot/len(args)
    return res
print(calculate_average(10, 20, 30))  # 20
print(calculate_average(5, 10))       # 7.5
print(calculate_average())            # 0

print("********************************")
def create_profile(name, **kwargs):
    res = {"name": name}
    for key, value in kwargs.items():
        res[key] = value
    return res
print(create_profile(
    "Anna",
    age=25,
    city="London",
    profession="Developer"
))
#OR
def create_profile1(name, **kwargs):
    return {"name": name, **kwargs }
print(create_profile1(
    "Anna",
    age=25,
    city="London",
    profession="Developer"
))

print("********************************")
def calculate_price(price, *discounts):
    res = price
    for disc in discounts:
        res = res*(100 - disc) / 100
    return res
print(calculate_price(1000, 10, 20))


print("********************************")
def filter_info(min_age=18, **kwargs):
    res = {}
    for key,value in kwargs.items():
        if value >= min_age:
            res[key] = value
    return res
print(filter_info(
    min_age=21,
    Anna=25,
    John=17,
    Mike=30,
    Kate=20
))
print("********************************")
def student_results(name, *grades, passing_score=60):
    res = {"name": name}
    tot = 0
    for gr in grades:
        tot += gr
    avg = tot / len(grades)
    res["avg"] = avg
    res["quantity"] = len(grades)
    pas = []
    for gr in grades:
        if gr >= passing_score:
            pas.append(gr)
    res["passed"] = pas
    return res

print(student_results(
    "Anna", 80, 90, 50, 70,
    passing_score=60
))

print("********************************")
def create_product(name, price, *tags, **details):
    res = {"name": name, "price": price, "tags": tags, **details}
    return res
print(create_product(
    "Laptop",
    1200,
    "Electronics",
    "Technology",
    brand="Apple",
    color="Silver",
    warranty=2
))

print("********************************")
def employee_report(department, *salaries, **employees):
    res = {
            "department":department, 
            "quantity_empl": len(employees.items()), 
            "total_salaries": sum(salaries),
            "avg_salaries": sum(salaries) / len(employees.items()),
            **employees
        }
    return res
print(employee_report(
    "IT",
    3000, 4000, 5000,
    Anna="Developer",
    John="Tester",
    Mike="Manager"
))