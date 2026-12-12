student = [
    {
        "name": "Sufiya",
        "email": "sufiya@gmail.com",
        "mobile": "1234567890"
    },
    {
        "name": "Aisha",
        "email": "aisha@gmail.com",
        "mobile": "0987654321"
    }
]

print("Student list:", student)

student.append({
    "name": "Zara",
    "email": "zara@gmail.com",
    "mobile": "1122334455"
})

print("\nStudent list after adding:", student)

for s in student:
    print("Name:", s["name"])
for s in student:
    print("Email:", s["email"])
for s in student:
    print("Mobile:", s["mobile"])

for s in student:
    print("Name:", s["name"])
    print("Mobile:", s["mobile"])
    print("----------------")

for s in student:
    print("Name:", s["name"])
    print("Email:", s["email"])
    print("----------------")

for s in student:
    print("Email:", s["email"])
    print("Mobile:", s["mobile"])
    print("----------------")
