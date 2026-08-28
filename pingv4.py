import sys
import time
import struct

from scapy.all import IP, ICMP, Raw, send


DESTINO = "127.0.0.1"


def crear_payload(caracter):
    # Timestamp similar al utilizado por ping
    tiempo_actual = time.time()
    segundos = int(tiempo_actual)
    microsegundos = int((tiempo_actual - segundos) * 1_000_000)

    timestamp = struct.pack("!II", segundos, microsegundos)

    # Ping de macOS utiliza 48 bytes adicionales.
    # El primer byte contendrá el carácter y los demás
    # conservan un patrón de relleno.
    relleno = bytes(range(9, 56))

    datos = caracter.encode("utf-8") + relleno

    return timestamp + datos


def enviar_mensaje(mensaje):
    identificador = 12345

    for secuencia, caracter in enumerate(mensaje):
        payload = crear_payload(caracter)

        paquete = (
            IP(dst=DESTINO, ttl=64)
            / ICMP(
                type=8,
                code=0,
                id=identificador,
                seq=secuencia
            )
            / Raw(load=payload)
        )

        send(paquete, verbose=False)

        print(
            f"Paquete {secuencia}: "
            f"carácter='{caracter}', "
            f"payload={len(payload)} bytes"
        )

        time.sleep(1)


def main():
    if len(sys.argv) != 2:
        print(f'Uso: sudo python3 {sys.argv[0]} "mensaje"')
        sys.exit(1)

    mensaje = sys.argv[1]

    enviar_mensaje(mensaje)


if __name__ == "__main__":
    main()