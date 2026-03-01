import json

# data = {"student":{"name":"Harshit", "marks":[80, 90, 95]}, "faculty":{"name":"Subhash"}}
# print(data["student"]["name"])
# print(data["student"]["marks"][1])

# json_string = json.dumps(data, indent = 4, sort_keys=True)
# print(json_string)
# print(type(json_string))

# try:
#     bad_data = "{name: Harshit}"
#     json.loads(bad_data)
# except json.JSONDecodeError:
#     print("Invalid format")

# from datetime import datetime

# json_string =json.dumps(datetime.now().isoformat())

# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

# s1 = Student("Harshit", 90)
# json.dumps(s1.__dict__)

import dataclasses
from dataclasses import dataclass

@dataclass
class Student:
    name: str
    marks: int

s1 = Student("Harshit", 90)
json.dumps(dataclasses.asdict(s1))