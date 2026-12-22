print("*1*******************************")
students = {
    "Anna": [85, 90, 95, 80],
    "John": [60, 70, 75, 65],
    "Mike": [90, 95, 100, 85],
    "Kate": [75, 80, 85, 90]
}
def student_statistics(students):
    return  {key:{
        "average": round(sum(value)/len(value), 2),
        "max_grade": max(value),
        "min_grade": min(value)
    } 
           for key,value in students.items()}
print(student_statistics(students))

print("*2*******************************")
students = {
    "Anna": [85, 90, 95],
    "John": [50, 60, 55],
    "Mike": [90, 95, 100],
    "Kate": [70, 75, 80],
    "Alex": [88, 92, 94]
}
def filter_students(students, min_grade):
    return { key:{
            "average":round(sum(value)/len(value),2)
        }
        for key,value in students.items()
        if round(sum(value)/len(value)) > min_grade
    }
print(filter_students(students, 85))

print("*3*******************************")
products = [
    {"name": "Laptop", "price": 1200, "rating": 4.8},
    {"name": "Mouse", "price": 25, "rating": 4.2},
    {"name": "Phone", "price": 800, "rating": 4.9},
    {"name": "Keyboard", "price": 70, "rating": 4.5},
    {"name": "Monitor", "price": 350, "rating": 4.7}
]
def filter_products(products, min_price, min_rating):
    return {product["name"]:{"price": product["price"], "rating":product["rating"]} for product in products
            if product["price"] >= min_price and product["rating"] >= min_rating }
print(filter_products(products, 300, 4.7))

print("*4*******************************")
employees = {
    "Anna": {"salary": 3000, "department": "IT"},
    "John": {"salary": 2500, "department": "HR"},
    "Mike": {"salary": 4000, "department": "IT"},
    "Kate": {"salary": 3500, "department": "Finance"},
    "Alex": {"salary": 2800, "department": "IT"}
}
def department_statistics(employees):
    dept = {}
    for name, info in employees.items():
        department = info["department"]
        salary = info["salary"]
        dept.setdefault(department, []).append(salary)
    res = {
        department: round(sum(salaries)/len(salaries),2)
        for department,salaries in dept.items()
    }  
    return res
print(department_statistics(employees))

 #OR
def department_statistics2(employees):
    dept = {}
    for key, value in employees.items():
        department = value["department"]
        salary = value["salary"]
        if department in dept:
            dept[department].append(salary)
        else:  
            dept[department] = [salary]
    return {
        key: round(sum(value)/len(value),2)
        for key,value in dept.items()
    }
print(department_statistics2(employees))

print("*5*******************************")
products = [
    {"name": "Laptop", "price": 1200, "category": "Electronics"},
    {"name": "Mouse", "price": 25, "category": "Accessories"},
    {"name": "Phone", "price": 800, "category": "Electronics"},
    {"name": "Keyboard", "price": 70, "category": "Accessories"},
    {"name": "Monitor", "price": 350, "category": "Electronics"}
]
def group_products(products):
    grouped = {}
    for product in products:
        category = product["category"]
        item = product["name"]
        grouped.setdefault(category,[]).append(item)
   
    return grouped   
print(group_products(products))

#OR
def group_products2(products):
    grouped2 = {}
    for product in products:
        category = product["category"]
        if category in grouped2:
            grouped2[category].append(product["name"])
        else:
            grouped2[category] = [product["name"]]
    return grouped2
print(group_products2(products))

print("*6*******************************")
students = {
    "Anna": {
        "grades": [85, 90, 95],
        "attendance": 95
    },
    "John": {
        "grades": [60, 70, 65],
        "attendance": 80
    },
    "Mike": {
        "grades": [90, 95, 100],
        "attendance": 98
    },
    "Kate": {
        "grades": [75, 80, 85],
        "attendance": 90
    }
}
def analyze_performance(students):
    return {
        key:{
            "average": round(sum(value["grades"])/len(value["grades"]),2),
            "attendance": value["attendance"]
        }
        for key,value in students.items()
        if round(sum(value["grades"])/len(value["grades"]),2) >= 85 and value["attendance"] >= 90
    }
print(analyze_performance(students))

print("*7*******************************")
products = [
    {"name": "Laptop", "price": 1200, "category": "Electronics"},
    {"name": "Mouse", "price": 25, "category": "Accessories"},
    {"name": "Phone", "price": 800, "category": "Electronics"},
    {"name": "Keyboard", "price": 70, "category": "Accessories"},
    {"name": "Monitor", "price": 350, "category": "Electronics"}
]
def most_expensive_by_category(products):
    group = {}
    for product in products:
        category = product["category"]
        if category in group:
            if product["price"] > group[category]["price"]:
                group[category] = {"name": product["name"], "price": product["price"]}
        else:
            group[category] = {"name": product["name"], "price": product["price"]}
    return group
print(most_expensive_by_category(products))

print("*8*******************************")
students = {
    "Anna": [85, 90, 95, 90],
    "John": [90, 85, 90, 85],
    "Mike": [95, 95, 90, 100],
    "Kate": [85, 90, 85, 90]
}
def student_ranking(students):
    avg = {
        key: round(sum(value)/len(value),2) for key,value in students.items()
    }
    coun = {}
    for key,value in students.items():
        cn = 0
        for mark in value:
            if mark >=90:
                cn+=1
        coun[key] = cn
    res = []
    for i in range(len(students.items())):
        tupl = (list(students.keys())[i], list(avg.values())[i], list(coun.values())[i])
        res.append(tupl)
    srt = sorted(res, key=lambda item: (-item[1], -item[2], item[0]))
    return srt
print(student_ranking(students))

print("*9*******************************")
sales = [
    {"employee": "Anna", "amount": 1200, "region": "North"},
    {"employee": "John", "amount": 800, "region": "South"},
    {"employee": "Mike", "amount": 1500, "region": "North"},
    {"employee": "Kate", "amount": 900, "region": "South"},
    {"employee": "Alex", "amount": 1100, "region": "North"}
]
def sales_analysis(sales):
    group = {}
    
    for sale in sales:
        region = sale["region"]
        if region in group:
            group[region].append(sale["amount"])
        else:
            group[region] = [sale["amount"]]
            #group[region] = sale["amount"]
    print(group)
    return {region: sum(amount)
        for region,amount in group.items()}
print(sales_analysis(sales))

print("*10*******************************")
students = {
    "Anna": {
        "grades": [85, 90, 95, 100],
        "attendance": 95,
        "city": "London"
    },
    "John": {
        "grades": [60, 70, 75, 65],
        "attendance": 80,
        "city": "Manchester"
    },
    "Mike": {
        "grades": [90, 95, 100, 95],
        "attendance": 98,
        "city": "London"
    },
    "Kate": {
        "grades": [80, 85, 90, 85],
        "attendance": 92,
        "city": "Bristol"
    },
    "Alex": {
        "grades": [95, 90, 85, 100],
        "attendance": 96,
        "city": "London"
    }
}
def advanced_student_analysis(students):
    avg = {
        key: round(sum (value["grades"]) / len(value["grades"]), 2)
        for key,value in students.items()
        if round(sum (value["grades"]) / len(value["grades"]), 2) >= 85
    }
    att = {
        key: value["attendance"] 
        for key,value in students.items()
        if value["attendance"] >= 90 and key in avg
    }
    count = {}
    for key,value in students.items(): 
        if key not in att :
            continue
        cn = 0
        for grade in value["grades"]:
            if grade >= 90:
                cn+=1
        count[key] = cn
    
    res = []
    for key,value in count.items():
        tr = (key, avg[key], count[key], students[key]["city"])
        res.append(tr)
    srt = sorted(res, key=lambda item:(-item[1], -item[2], item[0]))
    return srt
print(advanced_student_analysis(students))











print("*11**************************---------------------------------*****")
students = {
    "Anna": [85, 90, 95, 90],
    "John": [90, 85, 90, 85],
    "Mike": [95, 95, 90, 100],
    "Kate": [85, 90, 85, 90],
}

def student_ranking(students):
    ranking = []

    for name, grades in students.items():
        avg_grade = round(sum(grades) / len(grades), 2)
        count_90 = sum(1 for grade in grades if grade >= 90)
        ranking.append((name, avg_grade, count_90))

    return sorted(ranking, key=lambda item: (-item[1], -item[2], item[0]))

print(student_ranking(students))