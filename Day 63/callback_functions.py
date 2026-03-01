# def greet():
#     print("Hello world")

# def execute(callback):
#     callback()

# execute(greet) # execute(greet) -> greet() -> Hello world

# def calculate(a, b, callback):
#     result = a + b
#     callback(result)

# def show_result(res):
#     print(f"Result: {res}")

# calculate(5, 3, show_result) # calculate(5, 3, show_result) -> result = 8, show_result(8) -> Result: 8

students = [
    {"name": "Aman", "marks": 90},
    {"name": "Ravi", "marks": 80},
    {"name": "Priya", "marks": 95}
]


# def get_marks(student):
#     return student["marks"]

# students.sort(key=get_marks) # sort method list me se ek dictionary uthayega aur fir use get_marks ko dedega aur get_marks marks return karke sort ko wapas dega jiske base pe humari sorting hogi.
# print(students)

students.sort(key=lambda x: x["marks"])
print(students)