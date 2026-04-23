
for i in range(1,6):
    for z in range(1,6):
        if z == 3 or i == 3:
            print("*", end=" ")
        else:
            print("-", end=" ")
    print()

print()

for i in range(1,6):
    for z in range(1,6):
        if i == 1 or z == 1 or i == 5 or z == 5:
            print("*", end=" ")
        else:
            print("-", end=" ")
    print()