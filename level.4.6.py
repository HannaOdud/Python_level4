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
        st = [s.strip() for s in filename]

print("**5******************************")


print("**6******************************")


print("**7******************************")