import sys

from scapy.all import rdpcap, ICMP, Raw


VERDE = "\033[92m"
RESET = "\033[0m"

ID_MENSAJE = 12345


def descifrar_cesar(texto, corrimiento):
    resultado = []

    for caracter in texto:
        if 'a' <= caracter <= 'z':
            posicion = ord(caracter) - ord('a')
            nueva_posicion = (posicion - corrimiento) % 26
            resultado.append(chr(nueva_posicion + ord('a')))

        elif 'A' <= caracter <= 'Z':
            posicion = ord(caracter) - ord('A')
            nueva_posicion = (posicion - corrimiento) % 26
            resultado.append(chr(nueva_posicion + ord('A')))

        else:
            resultado.append(caracter)

    return ''.join(resultado)


def extraer_mensaje(archivo):
    paquetes = rdpcap(archivo)

    transmisiones = []
    transmision_actual = []

    for paquete in paquetes:

        if ICMP not in paquete:
            continue

        icmp = paquete[ICMP]

        # Solo ICMP Echo Request generados por nuestro programa
        if icmp.type != 8 or icmp.id != ID_MENSAJE:
            continue

        if Raw not in paquete:
            continue

        datos = bytes(paquete[Raw].load)

        # El payload tiene:
        # 8 bytes de timestamp + 1 carácter + relleno
        if len(datos) < 9:
            continue

        secuencia = int(icmp.seq)
        caracter = chr(datos[8])

        # Una secuencia que vuelve a cero indica una nueva transmisión
        if secuencia == 0 and transmision_actual:
            transmisiones.append(transmision_actual)
            transmision_actual = []

        transmision_actual.append((secuencia, caracter))

    if transmision_actual:
        transmisiones.append(transmision_actual)

    if not transmisiones:
        return ""

    # Se utiliza la transmisión más larga.
    # Esto evita tomar pruebas anteriores, por ejemplo "hola".
    transmision = max(transmisiones, key=len)

    transmision.sort(key=lambda elemento: elemento[0])

    return ''.join(caracter for _, caracter in transmision)


def calcular_probabilidad(texto):
    palabras_comunes = {
        "el", "la", "los", "las",
        "de", "del", "en", "y",
        "a", "un", "una",
        "que", "por", "para",
        "con", "se", "es", "como"
    }

    palabras = texto.lower().split()

    puntaje = 0

    for palabra in palabras:
        if palabra in palabras_comunes:
            puntaje += 2

    return puntaje


def main():
    if len(sys.argv) != 2:
        print(f"Uso: python3 {sys.argv[0]} archivo.pcapng")
        sys.exit(1)

    archivo = sys.argv[1]

    mensaje_cifrado = extraer_mensaje(archivo)

    if not mensaje_cifrado:
        print("No se encontró un mensaje ICMP válido.")
        sys.exit(1)

    print("Mensaje capturado:")
    print(mensaje_cifrado)
    print()

    posibilidades = []

    for corrimiento in range(26):
        texto = descifrar_cesar(mensaje_cifrado, corrimiento)
        puntaje = calcular_probabilidad(texto)

        posibilidades.append(
            (corrimiento, texto, puntaje)
        )

    mejor = max(posibilidades, key=lambda elemento: elemento[2])

    for corrimiento, texto, _ in posibilidades:

        if corrimiento == mejor[0]:
            print(
                VERDE
                + f"{corrimiento:2}: {texto}"
                + RESET
            )
        else:
            print(f"{corrimiento:2}: {texto}")


if __name__ == "__main__":
    main()