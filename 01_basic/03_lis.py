list = [1, 2, 3, 4, 5]
list2 = ["a", "b", "c", "d", "e"]
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

print(list[-1])  # 5
print(matrix[1][2])  # 6

#Slicing
print(list[1:4])  # [2, 3, 4]
print(list2[1:4])  # ['b', 'c', 'd']
print(list[:3]) # [1, 2, 3]
print(list[3:]) # [4, 5]
print(list[:]) # [1, 2, 3, 4, 5]

# list[desde:hasta:paso]

print(list[1:4:2])  # [2, 4]

# Comprehensions
squared = [x**2 for x in list]
print(squared)  # [1, 4, 9, 16, 25]

unicos_pares = {x for x in [1, 2, 2, 3, 4, 4] if x % 2 == 0}
print(unicos_pares)  # {2, 4}

longitudes = {palabra: len(palabra) for palabra in ["sol", "luna", "estrella"]}
print(longitudes)  # {'sol': 3, 'luna': 4, 'estrella': 8}

list2Mayusculas = [x.upper() for x in list2]
print(list2Mayusculas)  # ['A', 'B', 'C', 'D', 'E']

for num in range(1, 6):
    print(num)  # 1, 2, 3, 4, 5