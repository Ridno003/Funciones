palindromo = input("Introduce una palabra: ")

invertida = ""

for letra in palindromo:
    invertida = letra + invertida

if palindromo == invertida:
    print("Es un palíndromo")
else:
    print("No es un palíndromo")