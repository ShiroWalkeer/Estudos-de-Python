#Python Crash Course Second Edition - Part 1 - Capitulo 04 - Ex: 03
for value in range(1,6):
    print(value)
    #range pode ser usado para criar uma lista de forma rápida
numbers = list(range(1,6))
print(numbers)
# pode atribuir uma progressão ao range com o 3 temro dentro dos ()
even_numbers = list(range(2,11,2))
print(even_numbers)
squares = []
for value in range(1,11):
    square=value**2
    squares.append(square)
    #squares.append(value**2) - forma alternativa e mais compacta
print(squares)
