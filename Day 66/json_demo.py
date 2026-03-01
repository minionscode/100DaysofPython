import json

# data = {"name": "Harshit", "age": 22, "course": "BTech"}
# with open("data.json", "w") as f:
#     json.dump(data, f, indent =4)

with open("data.json", "r") as f:
    loaded_data = json.load(f)
    print(loaded_data)
    print(json.dumps(loaded_data))

# with open("data.json", "r") as f:
#     json.loads()

 '{"name": "harshit", "age": 22}'