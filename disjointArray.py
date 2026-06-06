disjoint1 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
parent = []
for num in disjoint1:
    parent.append(-1)

print(disjoint1)
print(parent)


def findElement(number):
    if parent[disjoint1[number]] is -1:
        disjoint1[number] = number
