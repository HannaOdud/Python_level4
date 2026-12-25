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
        if item["price"] >= min_price and item["rating"] >= min_rating and item["stock"] >= min_stock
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
        value["city"]: [key for key,inner_value in students.items() if value["city"] == inner_value["city"]]
        for key, value in students.items()
    }
print(group_students(students))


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