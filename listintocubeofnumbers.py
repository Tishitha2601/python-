numbers = [1, 2, 3, 4, 5, 6, 7]
cubes = []
for num in numbers:
    if num % 2 != 0:
        cubes.append(num * num * num)
print("Original List:", numbers)
print("Cubes of Odd Numbers:", cubes)