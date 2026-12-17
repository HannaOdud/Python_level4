def square_numbers(numbers):
    res = list(map(lambda num: num ** 2, numbers))

    return res
print(square_numbers([1, 2, 3, 4, 5]))
# [1, 4, 9, 16, 25]

print("2********************************")
def filter_even(numbers):
    res = list(filter(lambda num: num % 2 == 0, numbers ))
    return res
print(filter_even([1, 2, 3, 4, 5, 6, 7, 8]))
# [2, 4, 6, 8]

print("3********************************")
def convert_names(names):
    res = list(map(lambda name: name.upper(), names ))
    return res
print(convert_names(["anna", "john", "mike"]))
# ["ANNA", "JOHN", "MIKE"]

print("4********************************")
def filter_long_words(words, min_length):
    res = list( filter(lambda word: len(word) >= min_length, words ))
    return res
print(filter_long_words(
    ["Python", "Java", "C", "JavaScript", "Go"], 4
))
# ["Python", "Java", "JavaScript"]

print("5********************************")
def sort_by_length(words):
    res = sorted(words, key = lambda word: len(word))
    return res
print(sort_by_length(["Python", "C", "Java", "JavaScript"]))
# ["C", "Java", "Python", "JavaScript"]

print("6********************************")
def filter_and_multiply(numbers):
    res = list(map(
        lambda num: num * 10,
        filter(lambda num: num > 5, numbers)
    ))
    return res
print(filter_and_multiply([1, 5, 6, 8, 10]))
# [60, 80, 100]

print("7********************************")
students = {
    "Anna": 85,
    "John": 92,
    "Mike": 78,
    "Kate": 95
}
def sort_students(students):
    res = sorted(
        students.items(), key = lambda item: item[1], reverse=True
    )
    return res
print(sort_students(students))
# [("Kate", 95), ("John", 92), ("Anna", 85), ("Mike", 78)]


print("8********************************")
products = [
    {"name": "Laptop", "price": 1200},
    {"name": "Mouse", "price": 25},
    {"name": "Phone", "price": 800},
    {"name": "Keyboard", "price": 70}
]

def filter_products(products, min_price):
    res = list(filter(
        lambda item: item["price"] > min_price, products
    ))
    return res
print(filter_products(products, 100))


print("9********************************")
def process_numbers(numbers):
    res = list(
        filter(lambda num: num > 0, numbers))
    res1 = list(map(lambda num: num ** 2,res))
    res2 = sorted(res1, reverse=True)
    return res2
print(process_numbers([-5, 2, 8, -3, 4, 1]))
# [64, 16, 4, 1]


print("10********************************")
students = {
    "Anna": [85, 90, 95],
    "John": [50, 60, 55],
    "Mike": [90, 95, 100],
    "Kate": [70, 75, 80]
}

def analyze_students(students, min_grade):
    res1 = list(filter(lambda item: (sum(item[1])/len(item[1])) >=min_grade, students.items())) 
    res2 = sorted(res1, key=lambda item:  (sum(item[1])/len(item[1])), reverse=True)
    res3 = list(map(
        lambda item: (item[0], sum(item[1]) / len(item[1])),
        res2
    ))
    return res3
print(analyze_students(students, 80))