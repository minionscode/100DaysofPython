# def login(username: str, password: int) -> bool:
#     if username == "admin" and password == 1234:
#         return True
#     return False

# from typing import NewType

# UserID = NewType("UserID", int)
# ProductID = NewType("ProductID", int)

# def user(userid: UserID):
#     print(type(userid))
#     return userid

# user(123)

# from typing import NewType
# from dataclasses import dataclass

# UserID = NewType("UserID", int)

# class user:
#     id: UserID
#     name: str

from typing import Dict

student: Dict[str, int] = {"name": "Alice", "age": 20}
print(student)