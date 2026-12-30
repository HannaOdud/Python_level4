print("*1*******************************")
students = ["Anna", "John", "Mike", "Kate", "Alex"]
def number_students(students):
    res = {}
    for index, student in enumerate(students, start=1):
        res[index] = student
    return res
print(number_students(students))

print("*2*******************************")
names = ["Anna", "John", "Mike", "Kate"]
ages = [20, 22, 19, 21]
cities = ["London", "Manchester", "Bristol", "London"]
def combine_data(names, ages, cities):
    res = []
    for name, age, city in zip(names, ages, cities):
        dict = {
            "name": name,
            "age": age,
            "city": city
        }
        res.append(dict)
    return res
print(combine_data(names, ages, cities))

print("*3*******************************")
students = {
    "Anna": [90, 85, 95, 100],
    "John": [70, 75, 80, 85],
    "Mike": [95, 100, 90, 95],
    "Kate": [80, 85, 90, 95]
}
def check_students(students):
    res = {
        key: {
           "has_perfect_grade": any(grade == 100 for grade in value),
            "all_passed": all(grade >= 60 for grade in value)
        }
        for key,value in students.items()
    }
    return res
print(check_students(students))

print("*4*******************************")
sales = [
    {"employee": "Anna", "amount": 1200},
    {"employee": "John", "amount": 800},
    {"employee": "Anna", "amount": 500},
    {"employee": "Mike", "amount": 1500},
    {"employee": "John", "amount": 700},
    {"employee": "Anna", "amount": 300}
]
def sales_summary(sales):
    res = {}
    for item in sales:
       employ = item["employee"] 
       amount = item["amount"]
       res[employ] = res.get(employ, 0) + amount
    return res
print(sales_summary(sales))

from collections import defaultdict
def sales_summary2(sales):
    res = defaultdict(int)
    for item in sales:
        res[item["employee"]] += item["amount"]
    return res
print(sales_summary2(sales))

print("*5*******************************")
python_students = {"Anna", "John", "Mike", "Kate"}
java_students = {"John", "Kate", "Alex", "Emma"}
def compare_courses(python_students, java_students):
    return {
        "both": python_students.intersection(java_students), #&
        "only_python": python_students.difference(java_students), #-
        "only_java": java_students.difference(python_students), #-
        "all_students": python_students | java_students #union
    }
    
print (compare_courses(python_students, java_students))


print("**6******************************")
products = [
    {"name": "Laptop", "price": 1200, "rating": 4.8, "sales": 100},
    {"name": "Mouse", "price": 25, "rating": 4.2, "sales": 500},
    {"name": "Phone", "price": 800, "rating": 4.9, "sales": 200},
    {"name": "Keyboard", "price": 70, "rating": 4.5, "sales": 300},
    {"name": "Monitor", "price": 350, "rating": 4.7, "sales": 150}
]
def rank_products(products):
    before_last = sorted(products, key=lambda item: ( -item["rating"], -item["sales"], item["price"], item["name"] ))
    return [(item["name"], item["rating"], item["sales"], item["price"])
            for item in before_last]

print(rank_products(products))


print("**7******************************")
students = {
    "Anna": [True, True, True, True, True],
    "John": [True, False, True, True, False],
    "Mike": [True, True, True, True, True],
    "Kate": [True, True, False, True, True],
    "Alex": [False, False, True, True, False]
}
def attendance_analysis(students):
    res = {}
    for name,value in students.items():
        attendance_count = len([1 for item in value if item == True])
        attendance_rate = round((attendance_count / len(value) * 100),2)
        perfect_attendance = all([item for item in value])
        #perfect_attendance = all(value)
        res[name] = {
            "attendance_count": attendance_count,
            "attendance_rate": attendance_rate,
            "perfect_attendance": perfect_attendance
        }
    return res
print(attendance_analysis(students))


print("**8******************************")
customer_a = {"Laptop", "Mouse", "Keyboard", "Monitor"}
customer_b = {"Mouse", "Keyboard", "Phone"}
customer_c = {"Mouse", "Phone", "Tablet"}

def purchase_analysis(customer_a, customer_b, customer_c):
    return {
        "all_three": customer_a & customer_b  &  customer_c,
        "at_least_two": (customer_a & customer_b) |
                        (customer_a & customer_c) |
                        (customer_b & customer_c),
        "only_a": customer_a - customer_b - customer_c,
        "all_products": customer_a | customer_b | customer_c
    }
print(purchase_analysis(customer_a, customer_b, customer_c))

print("**9******************************")
students = [
    {"name": "Anna", "grades": [90, 95, 85], "attendance": 95},
    {"name": "John", "grades": [85, 90, 80], "attendance": 90},
    {"name": "Mike", "grades": [95, 100, 90], "attendance": 98},
    {"name": "Kate", "grades": [90, 90, 85], "attendance": 92},
    {"name": "Alex", "grades": [80, 85, 90], "attendance": 85}
]
def advanced_ranking(students):
    res = []
    for st in students:
        avg = sum(st["grades"]) / len(st["grades"])
        mark = len([1 for grade in st["grades"] if grade >= 90])
        if avg >= 85 and st["attendance"] >= 90:
            res.append((st["name"], avg, mark, st["attendance"]))
    return sorted(res, key=lambda item: (-item[1], -item[2], -item[3], item[0]))
print(advanced_ranking(students))

print("**10******************************")
employees = [
    {"name": "Anna", "department": "IT", "salary": 3000, "skills": {"Python", "SQL", "Git"}},
    {"name": "John", "department": "HR", "salary": 2500, "skills": {"Excel", "Communication"}},
    {"name": "Mike", "department": "IT", "salary": 4000, "skills": {"Python", "SQL", "Docker"}},
    {"name": "Kate", "department": "Finance", "salary": 3500, "skills": {"Excel", "SQL"}},
    {"name": "Alex", "department": "IT", "salary": 2800, "skills": {"Python", "Git"}}
]

def advanced_employee_analysis(employees):
    it_skills_set = [em["skills"] for em in employees if em["department"] == "IT"]
    grouped = {
        "departments": {
            em["department"]:{
                "employees_count": sum([1 for person in employees if em["department"] == person["department"]]),
                "average_salary": sum([person["salary"] for person in employees if em["department"] == person["department"]]) / sum([1 for person in employees if em["department"] == person["department"]]),
                "max_salary": max([person["salary"] for person in employees if em["department"] == person["department"]]),
                "skills": set.union(*[person["skills"] for person in employees if em["department"] == person["department"]])

            }
            for em in employees
        },
        "python_experts": [em["name"] for em in employees if "Python" in em["skills"]],
        "common_it_skills": set.intersection(*it_skills_set) 
    }  
    return grouped  
print(advanced_employee_analysis(employees))

def advanced_employee_analysis2(employees):
    grouped = {}
    for employee in employees:
        department = employee["department"]
        grouped.setdefault(department, []).append(employee)
    
    result = {}
    for department, people in grouped.items():
        salaries = [person["salary"]for person in people]
        
        all_skills = set()
        for person in people:
            all_skills.update(person["skills"])

        result[department] = {
            "employees_count": len(people),
            "average_salary": round(sum(salaries) / len(salaries), 2),
            "max_salary": max(salaries),
            "skills": all_skills
        }
    it_employees = grouped["IT"]
    common_it_skills = set.intersection(
        *(person["skills"] for person in it_employees)
    )
    return {
        "departments": result,
        "python_experts": [person["name"]for person in employees
            if "Python" in person["skills"]],
        "common_it_skills": common_it_skills
    }
print(advanced_employee_analysis2(employees))