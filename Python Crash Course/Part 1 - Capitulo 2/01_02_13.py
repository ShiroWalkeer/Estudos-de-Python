#Python Crash Course Second Edition - Part 1 - Capitulo 02 - Ex: 13
word = "           time          "
word2 = "example"
message = "{} {}".format(word,word2)
print(message)
print(f"\t{word} {word2}")
print(f"{word2}\n{word}")
print(f"{word.rstrip()} {word2}")
print(f"{word.lstrip()} {word2}")
print(f"{word2} {word.strip()} {word2}")
#exemplo mostrando a remoção de espaços em branco da string
