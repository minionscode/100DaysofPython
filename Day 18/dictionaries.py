# Dictionaries in python
student = {
    "name": "Code Minions",
    "age": 22,
    "marks": 100
}
# print(type(student))
# print(student["name"])
# print(student["marks"])

# student["grade"] = "A+"
# print(student)
# student["marks"] = 200
# print(student)

# student["marks"] = 100
# print(student)

# result = student.pop("grade", None)
# print(student)
# print(result)

del student["grade"]
print(student)