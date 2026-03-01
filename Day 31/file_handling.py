# file handling in python
# f = open("file1.txt", "w")
# f.write("Hello Python\n")
# f.write("Hello File Handling")
# f.close()

# f = open("file1.txt", "r")
# content = f.read()
# print(content)

# f = open("file1.txt", "a")
# f.write("\nThis is append mode")
# f.close()

# f = open("newfile.txt", "x")
# f.write("This is exclusive create mode")
# f.close()

with open("file1.txt", "r") as f:
    content = f.read()
    print(content)