# import requests

# response = requests.get("https://httpbin.org/status/500")

# print(response)

import os

# print(os.getcwd())
# os.chdir(r"D:\YouTube\Codes\Day 73")

# os.remove("hello.py")

# os.mkdir("folder")
# os.makedirs("student/marks")
# for i in range(5):
#     os.mkdir(f"folder {i}")

# os.rmdir("__pycache__")

# if os.path.exists("D:\YouTube\Codes\Day 73\os_modle.py"):
#     print("File exists")
# else:
#     print("File does not exist")

# print(os.listdir("D:\YouTube\Codes\Day 51"))

# os.rename("os_module.py", "os_demo.py")

# os.remove(r"D:\YouTube\Codes\Day 51\notes.txt")

# print(os.path.join("Day 73", "os_demo.py"))

print(os.path.isfile("os_demo.py"))
print(os.path.isdir("Day 73"))

print(os.environ.get("MY_API_KEY"))