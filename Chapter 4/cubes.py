#Make a list of first 10 numbers, take a cube and print out the value of each cube

cubes_num = list(range(1,11))
cubes = []
for num in cubes_num:
    num = num ** 3
    cubes.append(num)

for cube in cubes:
    print(cube)