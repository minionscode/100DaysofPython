# Count the number of vowels, consonants, digits, spaces
# text = input("Enter text: ")
# v = c = d = s = 0
# for ch in text:
#     if ch.lower() in "aeiou":
#         v += 1
#     elif ch.isalpha():
#         c += 1
#     elif ch.isdigit():
#         d += 1
#     elif ch.isspace():
#         s += 1

# print(v, c, d, s)

# Second largest number (handle duplicates)
# nums = [12, 45, 7, 34, 45, 9]
# nums = list(set(nums))
# nums.sort()
# print("Second largest:", nums[-2])

# Word frequency counter (dictionary)
# sentence = "Welcome to Code Minions and Welcome to Python Language"
# words = sentence.lower().split()
# # print(words)
# freq = {}
# for w in words:
#     freq[w] = freq.get(w, 0) + 1
# print(freq)

# Function to filter even numbers using *args
# def even_numbers(*nums):
#     evens = []
#     for n in nums:
#         if n % 2 == 0:
#             evens.append(n)
#     return evens
# print(even_numbers(1, 2, 3, 4, 5, 6, 7, 8, 9))

# most frequent element in a tuple
t = (2, 3, 2, 5, 2, 1, 3)
max_item = None
max_count = 0
for i in t: # 2
    if t.count(i) > max_count: # 3> 0
        max_item = i # 2
        max_count = t.count(i) # 3
print("Most frequency:", max_item)