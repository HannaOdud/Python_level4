#Exception Handling.

print("**1******************************")
def safe_int(value):
    try: 
        return int(value)
    except ValueError :
        return "Invalid number"
print(safe_int("123"))    # 123
print(safe_int("Hello"))  # Invalid number
print(safe_int("45"))     # 45

print("**2******************************")
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except TypeError:
        return "Invalid data type"

print(safe_divide(10, 2))    # 5.0
print(safe_divide(10, 0))    # Cannot divide by zero
print(safe_divide(10, "2"))  # Invalid data type

print("**3******************************")
numbers = [10, 20, 30, 40]
def get_element(numbers, index):
    try:
        return numbers[index]
    except IndexError:
        return "Index out of range"
    except TypeError:
        return "Invalid index type"
    
print(get_element(numbers, 2))     # 30
print(get_element(numbers, 10))    # Index out of range
print(get_element(numbers, "one")) # Invalid index type

print("**4******************************")
students = {
    "Anna": 90,
    "John": 85,
    "Mike": 95
}
def get_student_grade(students, name):
    try:
        return students[name]
    except KeyError:
        return "Student not found."
print(get_student_grade(students, "Anna"))  # 90
print(get_student_grade(students, "Kate"))  # Student not found

print("**5******************************")
def convert_numbers(values):
    res = []
    for v in values:
        try:
            res.append(int(v))
        except ValueError: 
            return "Conversion error"
    return res            
print(convert_numbers(["10", "20", "30"]))
# [10, 20, 30]
print(convert_numbers(["10", "Hello", "30"]))
# Conversion error


print("**6******************************")
def calculate_average(grades):
    if len(grades) == 0:
        raise ValueError("Grades can not be empty")
    return sum(grades) / len(grades)
print(calculate_average([80, 90, 100]))  # 90.0
print(calculate_average([75, 85, 90]))   # 83.33

try: 
    print(calculate_average([]))
except ValueError as error:
    print(error)
finally: print("Finish program")


print("**7******************************")
def validate_age(age):
    if not isinstance(age, int):
        raise TypeError("Age must have type int.")
    if age > 120 or age < 0:
        raise ValueError ("Not valid age.")
    return True
try:
    print(validate_age(25))   # True
    print(validate_age(-5))   # ValueError
    print(validate_age(150))  # ValueError
    print(validate_age("25")) # TypeError
except (TypeError, ValueError) as error:
    print("Error occurred")


print("**8******************************")
students = [
    {"name": "Anna", "grade": "90"},
    {"name": "John", "grade": "85"},
    {"name": "Mike", "grade": "Hello"},
    {"name": "Kate", "grade": "95"},
    {"name": "Alex", "grade": "70"}
]
def process_students(students):
    res = {}
    for st in students:
        try:
            res[st["name"]] = int(st["grade"])
        except ValueError:
           print("Mistake occurred")
           #continue
    return res
print(process_students(students))

print("**9******************************")
products = [
    {"name": "Laptop", "price": "1200"},
    {"name": "Mouse", "price": "25"},
    {"name": "Phone", "price": "Hello"},
    {"name": "Keyboard", "price": "70"},
    {"name": "Monitor", "price": "350"}
]
def process_products(products):
    res = []
    for product in products:
        try:
            res_dict = {
                "name": product["name"],
                "price": float(product["price"])
            }
            res.append(res_dict)
        except ValueError:
            continue
    return res
print(process_products(products))

print("**10******************************")
employees = [
    {"name": "Anna", "salary": "3000"},
    {"name": "John", "salary": "2500"},
    {"name": "Mike", "salary": "Hello"},
    {"name": "Kate", "salary": "3500"},
    {"name": "Alex", "salary": "-100"}
]
def analyze_employees(employees):
    if len(employees) == 0:
        raise ValueError ("Your list is empty")
    employees_count = 0
    total = 0
    max_salary = 0
    res = {}
    for employee in employees:
        try:
           salary = float(employee["salary"])
        except :
            print("Error occurred.")
        else:
            if salary > 0:
                total += salary
                employees_count += 1
                if salary > max_salary:
                    max_salary = salary
    res = {
        "employees_count": employees_count,
        "average_salary": total / employees_count,
        "max_salary": max_salary
    }
    return res
print(analyze_employees(employees))



        
