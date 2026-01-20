# 1. Create a dictionary of 5 countries and their capitals
countries = {
    "India": "New Delhi",
    "USA": "Washington",
    "France": "Paris",
    "Germany": "Berlin",
    "Australia": "Canberra"
}

print(countries)

# 2. Access the capital of India
print(countries["India"])

# 3. Add Japan : Tokyo
countries["Japan"] = "Tokyo"
print(countries)

# 4. Update capital of USA
countries["USA"] = "New York"
print(countries)

# 5. Delete France
del countries["France"]
print(countries)

# 6. Create dictionary of students and marks
students = {
    "Aman": 85,
    "Neha": 90,
    "Riya": 88
}

# Print all student names
print(students.keys())

# 7. Print all marks
print(students.values())

# 8. Print all key-value pairs
print(students.items())

# 9. Safely access Rahul's marks
print(students.get("Rahul", "Not Found"))

# 10. Add multiple key-value pairs
students.update({
    "Rahul": 92,
    "Karan": 80
})

print(students)

#REMOVING ELEMENTS
# 11. pop(key) to remove Germany
countries = {
    "India": "New Delhi",
    "USA": "Washington",
    "Germany": "Berlin"
}

print(countries.pop("Germany"))
print(countries)

# 12. Pop non-existing key with default value
print(countries.pop("France", "Key Not Found"))

# 13. Clear all elements
countries.clear()
print(countries)

#COPYING
## 14. Copy dictionary and update copy
original = {"A": 10, "B": 20}
copy_dict = original.copy()

copy_dict["C"] = 30

print(original)
print(copy_dict)

#APPLICATIONS
## 15. Count frequency of words
sentence = "python is easy and python is powerful"
words = sentence.split()

freq = {}
for w in words:
    freq[w] = freq.get(w, 0) + 1

print(freq)

# 16. Products costing more than 100
products = {
    "Pen": 20,
    "Book": 150,
    "Bag": 600,
    "Pencil": 10
}

for item, price in products.items():
    if price > 100:
        print(item, price)

# 17. Check if Apple exists
fruits = {
    "Apple": 120,
    "Banana": 40
}

print("Apple" in fruits)

#18
marks = {
    "Aman": 85,
    "Neha": 92,
    "Riya": 88
}

max_student = max(marks, key=marks.get)
print(max_student)

#19
keys = ["name", "age", "city"]
values = ["Amit", 25, "Delhi"]

result = dict(zip(keys, values))
print(result)

#20
data = {
    "A": 1,
    "B": 2,
    "C": 3
}

swapped = {v: k for k, v in data.items()}
print(swapped)

#OTHER METHODS
# 11. copy() a set and modify the copy
set1 = {1, 2, 3}
set2 = set1.copy()
set2.add(4)

print(set1)
print(set2)

# 12. clear() a set
set1.clear()
print(set1)

# 13. Remove duplicates from list using set
numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = set(numbers)
print(unique_numbers)

#APPLICATIONS
# 14. Unique characters in a string
text = "python"
unique_chars = set(text)
print(unique_chars)

# 15. Students playing both sports (intersection)
cricket = ["Aman", "Neha", "Riya", "Karan"]
football = ["Riya", "Karan", "Rahul"]

both = set(cricket).intersection(football)
print(both)

# 16. Students playing only cricket (difference)
only_cricket = set(cricket).difference(football)
print(only_cricket)

# 17. Unique words in a sentence
sentence = "python is easy and python is powerful"
words = set(sentence.split())
print(words)

# 18. Check if two sets are equal
a = {1, 2, 3}
b = {3, 2, 1}

print(a == b)

# 19. Check if at least one element is common
x = {1, 2, 3}
y = {3, 4, 5}

print(len(x.intersection(y)) > 0)

# 20. Count unique elements in a list
data = [10, 20, 20, 30, 40, 40, 50]
unique_count = len(set(data))
print(unique_count)

#others
# 1. Create a list of 3 dictionaries
students = [
    {"name": "Amit", "age": 20},
    {"name": "Neha", "age": 22},
    {"name": "Rahul", "age": 19}
]

# 2. Print the name of the first student
print(students[0]["name"])

# 3. Print all student names
for s in students:
    print(s["name"])

# 4. Add a new student Priya
students.append({"name": "Priya", "age": 21})
print(students)

# 5. Update Rahul's age to 20
for s in students:
    if s["name"] == "Rahul":
        s["age"] = 20

print(students)

# 6. Remove Neha from the list
students = [s for s in students if s["name"] != "Neha"]
print(students)

# 7. Find the oldest student
oldest = max(students, key=lambda x: x["age"])
print(oldest)

# 8. Students with age > 20
for s in students:
    if s["age"] > 20:
        print(s)

# 9. Convert to list of names
names = [s["name"] for s in students]
print(names)

# 10. Sort students by age
students.sort(key=lambda x: x["age"])
print(students)

#OTHERS
# 1. Create dictionary
students = {
    "names": ["Amit", "Neha", "Rahul"],
    "ages": [20, 22, 19]
}

# 2. Print first student's name and age
print(students["names"][0], students["ages"][0])

# 3. Add new student Priya, 21
students["names"].append("Priya")
students["ages"].append(21)
print(students)

# 4. Update Rahul's age to 20
index = students["names"].index("Rahul")
students["ages"][index] = 20
print(students)

# 5. Remove Neha and her age
idx = students["names"].index("Neha")
students["names"].pop(idx)
students["ages"].pop(idx)
print(students)

# 6. Student with maximum age
max_age = max(students["ages"])
max_index = students["ages"].index(max_age)
print(students["names"][max_index], max_age)

# 7. Students older than 20
for i in range(len(students["ages"])):
    if students["ages"][i] > 20:
        print(students["names"][i], students["ages"][i])

# 8. Convert to list of dictionaries
list_of_dicts = []
for i in range(len(students["names"])):
    list_of_dicts.append({
        "name": students["names"][i],
        "age": students["ages"][i]
    })

print(list_of_dicts)

# 9. Convert to Pandas DataFrame (if available)
try:
    import pandas as pd
    df = pd.DataFrame(students)
    print(df)
except:
    print("Pandas not available")

# 10. Sort students by age
combined = list(zip(students["names"], students["ages"]))
combined.sort(key=lambda x: x[1])

students["names"], students["ages"] = zip(*combined)
students["names"] = list(students["names"])
students["ages"] = list(students["ages"])

print(students)









