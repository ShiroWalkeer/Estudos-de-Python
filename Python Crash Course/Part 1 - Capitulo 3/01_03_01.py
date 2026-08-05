#Python Crash Course Second Edition - Part 1 - Capitulo 03 - Ex: 01
#Listas são atribuidas entre colchetes e cada elemento entre apostrofos
bicycles = ['trek','cannondale','redline','specialized']
print(bicycles)
#atribuindo um numero especifico dentro dos colchetes imprime apenas aquele
#elemento começando pelo 0
print(bicycles[0])
print(bicycles[1].title())
# -1 sempre imprime o ultimo elemento
print(bicycles[-1])
message = f"My first bicycle was a {bicycles[2].title()}."
print(message)
