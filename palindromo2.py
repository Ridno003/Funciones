def es_palindromo(palindromo):
    invertida = ""

    for letra in palindromo:
        invertida = letra + invertida

    if palindromo == invertida:
        return True
    else:
        return False


def main():
    palindromo = input("Introduce una palabra: ")

    if es_palindromo(palindromo):
        print("Es un palíndromo")
    else:
        print("No es un palíndromo")


if __name__ == "__main__":
    main()
