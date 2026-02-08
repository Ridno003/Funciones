def es_palindromo(palindromo):
    if palindromo == "":
        return True
    if palindromo[0] != palindromo[-1]:
        return False
    return es_palindromo(palindromo[1:-1])


def main():
    palindromo = input("Introduce una palabra: ")

    if es_palindromo(palindromo):
        print("Es un palíndromo")
    else:
        print("No es un palíndromo")


if __name__ == "__main__":
    main()
