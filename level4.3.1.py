print("*1*******************************")
def square_numbers(numbers):
    return  [num **2 for num in numbers]
print(square_numbers([1, 2, 3, 4, 5]))


print("*2*******************************")
def filter_positive(numbers):
    return [num for num in numbers if num > 0]
print(filter_positive([-5, 3, 0, -2, 8, 1]))

print("*3*******************************")
def even_or_odd(numbers):
    res = ["odd" if num%2==1 else "even" for num in numbers]
    return res
print(even_or_odd([1, 2, 3, 4, 5]))

print("*4*******************************")
def word_lengths(words):
    return {word:len(word) for word in words}
print(word_lengths(["Python", "Java", "C"]))

print("*5*******************************")
products = {
    "Laptop": 1200,
    "Mouse": 25,
    "Phone": 800,
    "Keyboard": 70
}
def filter_expensive(products, min_price):
    return {product:price for (product, price) in products.items() if price >=min_price}
print(filter_expensive(products, 100))

print("*6*******************************")
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
def flatten_matrix(matrix):
    return [num for row in matrix for num in row]
print(flatten_matrix(matrix))

print("*7*******************************")
def filter_matrix(matrix):
    return [num for row in matrix for num in row if num % 2 ==0]
print(filter_matrix(matrix))

print("*8*******************************")
students = {
    "Anna": [85, 90, 95],
    "John": [60, 70, 80],
    "Mike": [90, 95, 100]
}
def student_averages(students):
    res = {
        student: sum(grades) / len(grades)
        for student, grades in students.items()
    }
    return res
print(student_averages(students))

print("*9*******************************")
students = {
    "Anna": [85, 90, 95],
    "John": [50, 60, 55],
    "Mike": [90, 95, 100],
    "Kate": [70, 75, 80]
}
def filter_students(students, min_grade):
    res = {
        student: grades
        for student, grades in students.items()
        if (sum(grades) / len(grades)) >= min_grade
    }
    return res
print(filter_students(students, 80))


print("*10*******************************")
products = [
    {"name": "Laptop", "price": 1200, "category": "Electronics"},
    {"name": "Mouse", "price": 25, "category": "Accessories"},
    {"name": "Phone", "price": 800, "category": "Electronics"},
    {"name": "Keyboard", "price": 70, "category": "Accessories"}
]
def analyze_products(products, min_price):
    res = {
        product["name"]: {"price":product["price"], "category":product["category"]}
        for product in products
        if product["price"] >= min_price
    }
    return res
print(analyze_products(products, 100))