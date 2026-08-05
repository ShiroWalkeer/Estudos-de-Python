#Python Crash Course Second Edition - Part 1 - Capitulo 03 - Ex: 06
cars = ['bmw','audi','toyota','subaru']
print(cars)
#a função sorted temporariamente organiza a lista em ordem alfabética sem
#modificar a lista original
print(sorted(cars))
print(cars)
#a função sort organiza os elementos de uma lista em ordem alfabética
cars.sort()
print(cars)
#reverse coloca na ordem inversa de alfabética, também podemos utilizar a
#função .reverse() para inverter -> cars.reverse()
cars.sort(reverse=True)
print(cars)
cars.sort()
print(cars)
cars.reverse()
print(cars)
#a quantidade de elementos em uma lista pode ser obtida através da função
#len
print(len(cars))
