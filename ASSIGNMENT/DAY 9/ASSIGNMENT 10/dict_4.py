stud = {
    "Name": "HARI",
    "Roll Number": 101,
    "Standard": "12th",
    "Marks": 85
}
print("Student Details:", stud)

for key, value in stud.items():
    print(key, ":", value)

stud["Marks"] = 90

stud["City"] = "Pune"

print("Updated Dictionary:", stud)