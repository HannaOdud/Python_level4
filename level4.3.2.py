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
    return [product for product in products
            if product["price"] >= min_price and product["rating"] >= min_rating ]
print(filter_products(products, 300, 4.7))

print("*4*******************************")