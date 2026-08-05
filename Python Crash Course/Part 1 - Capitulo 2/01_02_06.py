#Python Crash Course Second Edition - Part 1 - Capitulo 02 - Ex: 06
first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
#f vem de format e serve para formatar/reestruturar algo, no caso ele vai pegar as
#variáveis de string dentro das chaves e uni-las em uma string maior chamada
#full_name
print(f"Hello, {full_name.title()}")
# nesse caso o f está permitindo que editemos a saida do print permitindo partes
# de string entre "" e parte em variável com a função .title()
