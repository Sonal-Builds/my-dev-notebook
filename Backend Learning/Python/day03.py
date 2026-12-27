# Lists

technologies = ["React","Python","JavaScript","Java","SQL","Azure"]
print(technologies)
print(technologies[0])
print(technologies[1])
print(technologies[-1])
technologies.append("dotNet")
technologies.append("Java")
print(technologies)
technologies.remove("Java")
print(technologies)
for tech in technologies:
    print(tech)
technologies = ["React","Python","JavaScript","Java","SQL","Azure"]
print(len(technologies))
print(technologies[1:3])
print(technologies[:3])
print(technologies[2:])
print(technologies[-2:])
print(technologies[::-1])

numbers = [10, 20, 30]
numbers.append(40)
numbers.insert(1, 15) # [10, 15, 20, 30, 40]
numbers.remove(30) # [10, 15, 20, 40]
numbers.pop() # [10, 15, 20]
numbers.reverse() # [20, 15, 10]
numbers.sort() # [10, 15, 20]
print(numbers)

employee = {
    "name":"sonal",
    "experience": 5,
    "technology": "React"
}

print(employee["name"])
print(employee["experience"])
# print(employee["age"])
print (employee.get("age"))
print (employee.get("age",32))


employee["gender"] = "M"
employee["technology"] = "React and Python"
print(employee)

for key in employee:
    print(key)

for value in employee.values():
   print(value)

for key, value in employee.items():
    print(key,value)

for user in employee:
    print(employee[user])

print(employee.pop("gender"))
print(employee)

employee = {
    "name": "sonal",
    "experience": "5",
    "address": {
        "city": "Bengaluru",
        "state": "karnataka"
    }
}

print(employee["address"]["city"])



