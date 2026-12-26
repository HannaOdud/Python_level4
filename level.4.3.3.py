print("*1*******************************")
students = {
    "Anna": [90, 85, 95, 100, 80],
    "John": [70, 75, 80, 65, 85],
    "Mike": [95, 100, 90, 95, 85],
    "Kate": [80, 85, 90, 75, 95],
    "Alex": [100, 95, 90, 85, 90]
}
def student_analysis(students):
    return {
        key: {
            "average": sum(value)/len(value),
            "high_grades": len([1 for grade in value if grade >= 90 ]),
            #sum(1 for grade in value if grade >= 90)
            "unique_grades": len(set(value))
        }
        for key,value in students.items()
    }
print(student_analysis(students))

print("*2*******************************")
products = [
    {"name": "Laptop", "price": 1200, "rating": 4.8, "stock": 10},
    {"name": "Mouse", "price": 25, "rating": 4.2, "stock": 50},
    {"name": "Phone", "price": 800, "rating": 4.9, "stock": 5},
    {"name": "Keyboard", "price": 70, "rating": 4.5, "stock": 0},
    {"name": "Monitor", "price": 350, "rating": 4.7, "stock": 15}
]
def filter_products(products, min_price, min_rating, min_stock):
    return {
        item["name"]: {
            "price": item["price"],
            "rating": item["rating"]
        }
        for item in products
        if item["price"] >= min_price and 
        item["rating"] >= min_rating and 
        item["stock"] >= min_stock
    }
print(filter_products(products, 70, 4.7, 15))

print("*3*******************************")
students = {
    "Anna": {"city": "London", "age": 20},
    "John": {"city": "Manchester", "age": 22},
    "Mike": {"city": "London", "age": 21},
    "Kate": {"city": "Bristol", "age": 20},
    "Alex": {"city": "Manchester", "age": 23},
    "Emma": {"city": "London", "age": 22}
}
def group_students(students):
    return {
        value["city"]: [
            key for key,inner_value in students.items() 
            if value["city"] == inner_value["city"]]
        for key, value in students.items()
    }
print(group_students(students))

def group_students2(students):
    grouped = {}

    for name, info in students.items():
        city = info["city"]
        grouped.setdefault(city, []).append(name)

    return grouped
print(group_students2(students))

print("*4*******************************")
employees = {
    "Anna": {"salary": 3000, "department": "IT"},
    "John": {"salary": 2500, "department": "HR"},
    "Mike": {"salary": 4000, "department": "IT"},
    "Kate": {"salary": 3500, "department": "Finance"},
    "Alex": {"salary": 2800, "department": "IT"},
    "Emma": {"salary": 3200, "department": "HR"}
}
def department_analysis(employees):
    return {
       value["department"]: {
           "average_salary": round(sum([inner_value["salary"] for key,inner_value in employees.items() if inner_value["department"] == value["department"]]) / 
           len([inner_value["salary"] for key,inner_value in employees.items() if inner_value["department"] == value["department"]]),2),
           "max_salary": max([inner_value["salary"] for key,inner_value in employees.items() if inner_value["department"] == value["department"]]),
           "min_salary":min([inner_value["salary"] for key,inner_value in employees.items() if inner_value["department"] == value["department"]]),    
           "employees_count" : len(employees.keys())    
       }
        for key,value in employees.items()
    }
print(department_analysis(employees))
print("*4.2*******************************")
def department_analysis2(employees):
    grouped = {}
    for name, info in employees.items():
        department = info["department"]
        salary = info["salary"]

        grouped.setdefault(department, []).append(salary)
    return {
    department: {
        "average_salary": round(sum(salaries) / len(salaries), 2),
        "max_salary": max(salaries),
        "min_salary": min(salaries),
        "employees_count": len(salaries)
    }
    for department, salaries in grouped.items()
    }
print(department_analysis2(employees))

    
print("*5*******************************")
products = [
    {"name": "Laptop", "price": 1200, "category": "Electronics"},
    {"name": "Mouse", "price": 25, "category": "Accessories"},
    {"name": "Phone", "price": 800, "category": "Electronics"},
    {"name": "Keyboard", "price": 70, "category": "Accessories"},
    {"name": "Monitor", "price": 350, "category": "Electronics"},
    {"name": "Headphones", "price": 150, "category": "Accessories"}
]
def category_analysis(products):
    return {
        item["category"]: {
            "count": len([ 1 for inner_item in products if inner_item["category"] == item["category"]]),
            "total_price": sum([inner_item["price"] for inner_item in products if inner_item["category"] == item["category"]]),
            "average_price": round(sum([inner_item["price"] for inner_item in products if inner_item["category"] == item["category"]]) /
            len(([inner_item["price"] for inner_item in products if inner_item["category"] == item["category"]])),2)
        }
        for item in products
    }
print(category_analysis(products))

print("**5.2****************************************************")
def category_analysis2(products):
    grouped = {}

    for item in products:
        category = item["category"]
        grouped.setdefault(category, []).append(item["price"])

    return {
        category: {
            "count": len(prices),
            "total_price": sum(prices),
            "average_price": round(sum(prices) / len(prices), 2)
        }
        for category, prices in grouped.items()
    }
print(category_analysis2(products))
print("*6*******************************")
students = {
    "Anna": {"grades": [90, 85, 95, 100], "attendance": 95},
    "John": {"grades": [70, 75, 80, 85], "attendance": 90},
    "Mike": {"grades": [95, 100, 90, 95], "attendance": 98},
    "Kate": {"grades": [80, 85, 90, 95], "attendance": 92},
    "Alex": {"grades": [100, 95, 90, 100], "attendance": 99}
}
def student_ranking(students):
    result = []
    for key,value in students.items():
        avg = sum(value["grades"]) / len(value["grades"])
        attend = value["attendance"]
        quant = len([1 for grade in value["grades"] if grade >= 90])
        if avg >= 85 and attend >=90:
            result.append((key, round(avg,2), quant))
    return sorted(result, key=lambda item: (-item[1], -item[2], item[0]))
print(student_ranking(students))

print("*7*******************************")
products = [
    {"name": "Laptop", "price": 1200, "category": "Electronics"},
    {"name": "Mouse", "price": 25, "category": "Accessories"},
    {"name": "Phone", "price": 800, "category": "Electronics"},
    {"name": "Keyboard", "price": 70, "category": "Accessories"},
    {"name": "Monitor", "price": 350, "category": "Electronics"},
    {"name": "Headphones", "price": 150, "category": "Accessories"}
]
def most_expensive_products(products):

    grouped = {}
    for item in products:
        category = item["category"]
        data = {"name": item["name"], "price": item["price"]}
        if category not in grouped:
            grouped[category] = {"max": data, "min": data}
        else:
            if item["price"] > grouped[category]["max"]["price"]:
                grouped[category]["max"] = data
            if item["price"] < grouped[category]["min"]["price"]:
                grouped[category]["min"] = data
    return grouped
print(most_expensive_products(products))

from collections import defaultdict
def most_expensive_products2(products):
    by_category = defaultdict(list)

    for item in products:
        by_category[item["category"]].append(
            {"name": item["name"], "price":item["price"]}
        )
    return {
      category: {
          "max": max(items, key=lambda x: x["price"]),
          "min": min(items, key=lambda x: x["price"]),
      }
      for category, items in by_category.items()
  }
print(most_expensive_products2(products))

print("*8*******************************")
sales = [
    {"employee": "Anna", "amount": 1200, "region": "North"},
    {"employee": "John", "amount": 800, "region": "South"},
    {"employee": "Mike", "amount": 1500, "region": "North"},
    {"employee": "Kate", "amount": 900, "region": "South"},
    {"employee": "Alex", "amount": 1100, "region": "North"},
    {"employee": "Emma", "amount": 1300, "region": "South"}
]
def sales_ranking(sales):
    group = {}
    for item in sales:
        name = item["employee"]
        sale_sum = item["amount"]
        group[name] = group.get(name, 0) + sale_sum
    res = []
    for key,value in group.items():
        res.append((key,value))
    print(res)
    return sorted(res, key=lambda x: (-x[1], x[0]))
print(sales_ranking(sales))


print("*9*******************************")
employees = {
    "Anna": {"salary": 3000, "department": "IT", "experience": 5},
    "John": {"salary": 2500, "department": "HR", "experience": 2},
    "Mike": {"salary": 4000, "department": "IT", "experience": 8},
    "Kate": {"salary": 3500, "department": "Finance", "experience": 6},
    "Alex": {"salary": 2800, "department": "IT", "experience": 3},
    "Emma": {"salary": 3200, "department": "HR", "experience": 4}
}
def employee_analysis(employees):
    res = {}
    for key,value in  employees.items():
        if value["salary"] >= 3000 and value[ "experience"] >= 4:
            res [key] = {
                "salary":value["salary"],
                "department": value["department"],
                "experience": value[ "experience"]
            }
    return res
print(employee_analysis(employees))

print("*10*******************************")
students = {
    "Anna": {
        "grades": [90, 85, 95, 100],
        "attendance": 95,
        "city": "London"
    },
    "John": {
        "grades": [70, 75, 80, 85],
        "attendance": 80,
        "city": "Manchester"
    },
    "Mike": {
        "grades": [95, 100, 90, 95],
        "attendance": 98,
        "city": "London"
    },
    "Kate": {
        "grades": [80, 85, 90, 95],
        "attendance": 92,
        "city": "Bristol"
    },
    "Alex": {
        "grades": [100, 95, 90, 100],
        "attendance": 99,
        "city": "London"
    }
}
def advanced_student_analysis(students):
    res = []
    for key,value in students.items():
        avg = sum(value["grades"]) / len(value["grades"])
        high_grades = len([ grade for grade in value["grades"] if grade >= 90])
        unique_grades = len(set(value["grades"]))
        if avg >= 85 and value["attendance"] >= 90:
            res.append((key, avg, high_grades,unique_grades,value["city"]))
    return sorted(res, key=lambda x:(
        -x[1], -x[2], -x[3], [0]
    ))
print(advanced_student_analysis(students))