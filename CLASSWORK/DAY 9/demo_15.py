l1 = [[11,22,33],[44,55,66],[77,88,99]]
print(l1)

print(l1[0][0])

print(l1[0][1])

print(l1[2][1])
for value in l1:
    print(value)

l1.append(100)

l1.append([110,120,130])
l1.pop()

l1.remove([11,22,33])

print(l1)