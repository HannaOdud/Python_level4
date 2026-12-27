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