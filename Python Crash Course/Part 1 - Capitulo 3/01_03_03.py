#Python Crash Course Second Edition - Part 1 - Capitulo 03 - Ex: 03
motorcycles = ['honda','yamaha','suzuki']
print(motorcycles)
#você pode substituir diretamente chamando o elemento da lista
motorcycles[0]='ducati'
print(motorcycles)
motorcycles[0]='honda'
#append acrescenta o elemento no final da lista
#você também pode iniciar uma lista vazia e ir colocando os elementos
motorcycles.append('ducati')
print(motorcycles)
#o insert coloca um elemento em uma posição especifica na lista movendo
#os outros elementos
motorcycles.insert(0,'toyota')
print (motorcycles)
#del remove um elemento da lista em uma determinada posição
del motorcycles[0]
print(motorcycles)
# a função pop retira o ultimo termo da lista quando não especificado
#podemos determinar um termo em especifico colocando a posição na lista
#dentro dos parentesis
popped_motorcycle = motorcycles.pop()
print(popped_motorcycle)
print(motorcycles)
motorcycles.pop(0)
print(motorcycles)
#você também pode remover um item diretamente da lista pelo o seu valor
motorcycles.remove('yamaha')
print(motorcycles)
