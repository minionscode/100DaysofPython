# file handling with advanced functions and modes
# file pointer
# f = open("file1.txt", "r")
# print(f.read())
# print(f.read())
# f.close()

# f = open("file1.txt", "r")
# print(f.tell())
# f.read(5)
# print(f.tell())
# f.close()

# f = open("file1.txt", "r")
# print(f.read(5))
# f.seek(0)
# print(f.read(5))
# f.close()

# f = open("file1.txt", "r+")
# print(f.read())
# f.write("\nNew line added using r+")
# f.close()

# f = open("file1.txt", "w+")
# f.write("Hello")
# f.seek(0)
# print(f.read())
# f.close()

# f = open("file1.txt", "a+")
# f.write("\n append line")
# f.seek(0)
# print(f.read())
# f.close()