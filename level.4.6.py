print("**1******************************")
def create_file(filename, text):
    with open(filename, "w", encoding="utf-8") as file:
        file.write(text)
    return "File created"
print(create_file("hello.txt", "Hello Python!"))

print("**2******************************")
def read_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            txt = file.read()
        return txt
    except FileNotFoundError:
        return "File not found"
print(read_file("hello.txt"))
# Hello Python!
print(read_file("unknown.txt"))
# File not found

print("**3******************************")
def append_to_file(filename, text):
    with open(filename, "a",encoding="utf-8") as file:
        file.write("\n"+text + "\n")
    return "Text added"
print(append_to_file("hello.txt", "Mike"))
print(append_to_file("students.txt", "Anna"))
print(append_to_file("students.txt", "John"))
print(append_to_file("students.txt", "Mike"))


print("**4******************************")
def read_students(filename):
    with open(filename, "r",encoding="utf-8") as file:
        st = file.readlines()
    return [s.strip() for s in st]
print(read_students("student.txt"))


print("**5******************************")
def analyze_file(filename):
    with open(filename, "r",encoding="utf-8") as file:
        lines = file.readlines()
    python_count = 0
    count_words = 0
    for line in lines:
        words = line.split()
        for word in words:
            count_words += 1
            if word.lower() == "python":
                python_count += 1
    res =  {
        "lines_count": len(lines),
        "words_count": count_words,
        "python_count": python_count
    }
    return res
print(analyze_file("text.txt"))           

print("**6******************************")
def copy_file(source, destination):
    try:
        with open( source, "r", encoding="utf-8") as file:
            content = file.read()
        with open(destination, "w", encoding="utf-8") as file2:
            file2.write(content)
        return "File copied"
    except FileNotFoundError:
        return "Source file not found" 
print(copy_file("students.txt", "students_copy.txt"))
# File copied

print("**7******************************")
def find_word(filename, word):
    with open(filename, "r", encoding="utf-8") as file:
        content = file.readlines()
    python_line = []
    for line in content:
        if word.lower() in line.lower():
            python_line.append(line.strip())  
    return python_line       
print(find_word("text.txt", "python")) 

print("**8******************************")
def read_numbers(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.readlines()
        #print(content)
        res = []
        for num in content:
            try:
                res.append(int(num.strip()))
            except ValueError:
                continue
        return res
    except FileNotFoundError:
        return "File not found"
print(read_numbers("number.txt"))

print("**9******************************")
def grades_statistics(filename):
    with open(filename, "r",encoding="utf-8") as file:
        content = file.readlines()
    print(content)
    grades = []
    for line in content:
        words = line.strip().split(",")
        if len(words) != 2:
            continue
        try:
            grades.append(int(words[1]))
        except ValueError:
            continue
    print(grades)
    if not grades:
        return "No valid grades"
    res = {
        "students_count": len(grades),
        "average_grade": sum(grades)/len(grades),
        "max_grade": max(grades),
        "min_grade":min(grades)
    }
    return res
print(grades_statistics("grades.txt"))

print("**10******************************")
def analyze_employees_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.readlines()
        print(content)
        info = []
        for line in content:
            item = line.strip().split(",")
            try: 
                salary = float(item[2])
            except ValueError:
                continue
            name = item[0]
            department = item[1]
            emp_object = {
                "name": name,
                "department": department,
                "salary": salary
            }
            info.append(emp_object)
        res = {}
        for item in info:
            department = item["department"]
            res.setdefault(department,{})
        for key, value in res.items():
            count_emp = sum([1 for item in info if item["department"] == key])
            avg = sum([item["salary"] for item in info if item["department"] == key]) / count_emp
            max_salary = max([item["salary"] for item in info if item["department"] == key])
            res[key] = {
                "employees_count": count_emp,
                "average_salary": round(avg,2),
                "max_salary": max_salary
            } 
        return res 
    except FileNotFoundError:
        return "File not found"

print(analyze_employees_file("employees.txt")) 

def analyze_employees_file2(filename):
    grouped = {}

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            cleaned = line.strip()
            if not cleaned:
                continue

            parts = [part.strip() for part in cleaned.spit(",")]
            if len(parts) != 3:
                continue

            name, department, salary_raw = parts
            if not name or not department:
                continue
            try:
                salary = float(salary_raw)
            except ValueError:
                continue

            if salary <=0 or salary != salary or salary == float("inf") or salary==float("-inf"):
                continue

            grouped.setdefault(department, []).append((name,salary))
    result = {}
    for department, records in grouped.items():
        salaries = [salary for _, salary in records]
        salaries = [salary for _, salary in records]
        top_employee, max_salary = max(records, key=lambda item: item[1])

        result[department] = {
            "employees_count": len(records),
            "average_salary": round(sum(salaries) / len(salaries), 2),
            "max_salary": float(max_salary),
            "top_employee": top_employee,
        }

    return result
print(analyze_employees_file2("employees.txt")) 