import sys


def cifrar_cesar(texto, corrimiento):
    resultado = []

    for caracter in texto:
        if 'a' <= caracter <= 'z':
            posicion = ord(caracter) - ord('a')
            nueva_posicion = (posicion + corrimiento) % 26
            resultado.append(chr(nueva_posicion + ord('a')))

        elif 'A' <= caracter <= 'Z':
            posicion = ord(caracter) - ord('A')
            nueva_posicion = (posicion + corrimiento) % 26
            resultado.append(chr(nueva_posicion + ord('A')))

        else:
            resultado.append(caracter)

    return ''.join(resultado)


def main():
    if len(sys.argv) != 3:
        print(f'Uso: python3 {sys.argv[0]} "texto" corrimiento')
        sys.exit(1)

    texto = sys.argv[1]

    try:
        corrimiento = int(sys.argv[2])
    except ValueError:
        print("El corrimiento debe ser un número entero.")
        sys.exit(1)

    texto_cifrado = cifrar_cesar(texto, corrimiento)
    print(texto_cifrado)


if __name__ == "__main__":
    main()