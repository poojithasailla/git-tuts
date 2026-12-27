# Python Basics Practice

name = "Poojitha"
age = 23
print("My name is", name)
print("My age is", age)

# List
skills = ["Python", "Pandas", "SQL", "Excel"]
print("\nMy Skills:")
for skill in skills:
    print("-", skill)

# Function
def add(a, b):
    return a + b

print("\nSum of 10 and 20 is:", add(10, 20))

# If condition
marks = 85
if marks >= 80:
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
else:
    print("Grade: C")