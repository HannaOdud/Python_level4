def calculate_sum(*args):
    tot = 0
    for num in args:
        tot += num
    return tot
print(calculate_sum(5, 10, 15))  # 30
print(calculate_sum(2, 4))      # 6
print(calculate_sum(100))       # 100

print("********************************")
def find_max(*args):
    max_n = float("-inf")
    for num in args:
        if num > max_n:
            max_n = num
    return max_n
print(find_max(5, 10, 15))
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
    avg = tot / len(args)
    return avg
print(calculate_average(5, 6, 7))
print(calculate_average())

print("********************************")

def create_profile(name, **kwargs):
    res = {"name": name}
    for key,value in kwargs.items():
        res[key] = value
    return res
    # return {"name": name, **kwargs}
print(create_profile(
    "Anna",
    age=25,
    city="London",
    profession="Developer"
))