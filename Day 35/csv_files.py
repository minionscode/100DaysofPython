# csv files in python
# import csv
# with open("students.csv", "w", newline="") as f:
#     writer = csv.writer(f)
#     writer.writerow(["Name", "Marks", "Age"])
#     writer.writerow(["Aman", 85, 20])
#     writer.writerow(["Riya", 90, 19])
#     writer.writerow(["Sam", 78, 21])

# import csv
# with open("students.csv", "r") as f:
#     reader = csv.reader(f)
#     header = next(reader)
#     for row in reader:
#         print(row)
    # print(header)

# import csv
# with open("students2.csv", "w", newline="") as f:
#     fieldnames = ["Name", "Marks", "Age"]
#     writer = csv.DictWriter(f, fieldnames=fieldnames)
#     writer.writeheader()
#     writer.writerow({"Name":"Aman", "Marks":80, "Age":20})
#     writer.writerow({"Name":"Riya", "Marks":90, "Age":19})

import csv
with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)