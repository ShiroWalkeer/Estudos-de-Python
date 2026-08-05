#Python Crash Course Second Edition - Part 1 - Capitulo 03 - Ex: 05
guests = ['Ana', 'Pedro', 'João']
print(f"Quero muito te ver {guests[0]}!")
print(f"Seria bom te ver {guests[1]}!")
print(f"A quanto tempo que não te vejo {guests[2]}!")
print("Gostaria de convidar a todos para jantar!")
print(f"que pena que você não pode {guests[0]}!")
n_consegue = guests[0]
guests[0] = 'Vania'
print(f"A {guests[0]} virá no lugar da {n_consegue}!")
print(f"Que bom que você pode vir {guests[0]}!\nVejo você na sexta às 19h!")
print(f"Que bom que você pode vir {guests[1]}!\nVejo você na sexta às 19h!")
print(f"Que bom que você pode vir {guests[2]}!\nVejo você na sexta às 19h!")
print("Consegui uma mesa maior irei chamar mais pessoas!")
guests.insert(0, 'Maria')
guests.insert(3, 'José')
guests.append('Paulo')
print(f"Até Sexta às 19 {guests[0]}!")
print(f"Até Sexta às 19 {guests[1]}!")
print(f"Até Sexta às 19 {guests[2]}!")
print(f"Até Sexta às 19 {guests[3]}!")
print(f"Até Sexta às 19 {guests[4]}!")
print(f"Até Sexta às 19 {guests[5]}!")
