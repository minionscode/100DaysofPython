# File handling programs
# reading from a file line by line
# with open("file1.txt", "r") as f:
#     for line in f:
#         print(line, end="")

# with open("file1.txt", "r") as f:
#     lines = f.readlines()
#     print(lines)

# with open("names.txt", "w") as f:
#     for i in range(1, 6):
#         f.write(f"Line number {i}\n")

# count = 0
# with open("file1.txt", "r") as f:
#     for line in f:
#         count += 1
# print("Total lines:", count)

# word = input("Enter word to search: ")
# found = False
# with open("file1.txt", "r") as f:
#     for line in f:
#         if word in line:
#             found = True
#             break

# if found: 
#     print("Word found in file")
# else:
#     print("Word not found")

# with open("file1.txt", "r") as src:
#     with open("copy.txt", "w") as dest:
#         for line in src:
#             dest.write(line)

# print("File copied successfully.")