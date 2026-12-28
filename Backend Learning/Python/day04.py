colors = ("Red", "Green", "Blue", "Green")
print(colors)
print(colors[0])
print(colors[-1])

product = ("Laptop", 50000, "Electronics")
name, price, category = product
print(name)
print(price)
print(category)

numbers = {10, 30, 20, 20, 30}
print(numbers)

fruits = {"Apple","Banana"}
fruits.add("Orange")
fruits.remove("Apple")

print(fruits)

group_a = {"john", "Emma", "David"}
group_b = {"Emma", "David", "Sophia"}

print(group_a.union(group_b))
print(group_a.intersection(group_b))
print(group_a.difference(group_b))
print(group_b.difference(group_a))

# Python Function
def greet(name):
    return f"Hello {name}"
print(greet("john"))

def calculate_total(price,quantity=2):
    total = price * quantity
    return total
result = calculate_total(500,4)
result = calculate_total(500)
# result = calculate_total(,4)
print(result)