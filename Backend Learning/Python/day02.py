experince = 5

if experince < 2:
    print("Junior Developer")
elif experince < 5:
    print("Mid-Level Developer")
else:    
    print("Senior Developer")

amount = 5000
has_receipt = True

if has_receipt:
    if amount < 2000:
        print("Not Required Approval")
    else:
        print("Approval Required")
else:
    print("Recepit Required")

for i in range(1,6):
    print(i)
print("---")
for i in range(2,10,2):
    print(i)
print("---")
for i in range(5):
    print(i)
print("---")
for i in range(5,0,-2):
    print(i)

print("While loop")
count = 1
while count <= 5:
    print(count)
    count += 1

print("break and continue")

for i in range(1,6):
    if i == 3:
        continue
    print(i)

print("nested loop")
for i in range(1,4):
    for j in range(1,3):
        print(i,j)
