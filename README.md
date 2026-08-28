# Laboratorio 01 - Criptografia

# Felipe Bustos López

Este repositorio contiene el desarrollo de las tres actividades del Laboratorio 1. Las pruebas de tráfico ICMP fueron realizadas de forma local utilizando la dirección `127.0.0.1`.

## Requisitos

- Python 3
- Scapy
- Wireshark

Para crear y activar el entorno virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install scapy
```

## Estructura

```text
LAB01/
├── cesar.py
├── pingv4.py
├── readv2.py
├── LAB01_ICMP.pcapng
├── Actividad01_img/
├── Actividad02_img/
└── Actividad03_img/
```

## Actividad 1, cifrado César

El archivo `cesar.py` recibe como parámetros un texto y un corrimiento. Cada letra se desplaza según el valor indicado, manteniendo los espacios y utilizando un alfabeto de 26 letras.

Ejemplo de ejecución:

```bash
python3 cesar.py "criptografia y seguridad en redes" 9
```

Resultado:

```text
larycxpajorj h bnpdarmjm nw anmnb
```

### Evidencia

![Ejecución del cifrado César](Actividad01_img/Actividad01_Terminal.png)

## Actividad 2, envío mediante ICMP

El archivo `pingv4.py` toma el mensaje cifrado y transmite un carácter por cada paquete ICMP Echo Request.

Para las pruebas se utilizó `127.0.0.1` como destino. Los paquetes fueron construidos manteniendo características observadas previamente en un ping normal de macOS:

- ICMP Type 8
- Code 0
- TTL 64
- Payload de 56 bytes
- Secuencia incremental
- Intervalo aproximado de un segundo entre paquetes

El identificador utilizado por el programa es `12345`, equivalente a `0x3039`.

Ejemplo:

```bash
sudo .venv/bin/python3 pingv4.py "larycxpajorj h bnpdarmjm nw anmnb"
```

Antes y después de la ejecución se generaron paquetes ICMP normales para realizar la comparación en Wireshark:

```bash
ping -c 3 127.0.0.1
```

La captura completa del tráfico utilizado en las pruebas se encuentra en:

```text
LAB01_ICMP.pcapng
```

### Evidencias

Ping normal previo:

![Ping inicial en Wireshark](Actividad02_img/PingInicial_Wireshark.png)

Ejecución de `pingv4.py`:

![Ejecución de pingv4](Actividad02_img/Actividad02_Terminal.png)

Primer carácter del mensaje observado en Wireshark:

![Primer carácter ICMP](Actividad02_img/Actividad02_Wireshark.png)

Último carácter del mensaje observado en Wireshark:

![Último carácter ICMP](Actividad02_img/Actividad02_Wireshark_final.png)

En esta última captura se observa el paquete con número de secuencia 32. El primer byte utilizado para transportar información posee el valor hexadecimal `0x62`, correspondiente al carácter ASCII `b`, que representa el último carácter del mensaje transmitido.

Ping normal posterior:

![Ping final en Wireshark](Actividad02_img/PingFinal_Wireshark.png)

## Actividad 3, recuperación del mensaje

El archivo `readv2.py` analiza la captura `LAB01_ICMP.pcapng` mediante Scapy.

El programa filtra los ICMP Echo Request que tienen el identificador `12345`, extrae el carácter almacenado en cada payload y reconstruye el mensaje cifrado:

```text
larycxpajorj h bnpdarmjm nw anmnb
```

Después prueba los 26 corrimientos posibles del cifrado César. La alternativa considerada más probable se muestra en verde mediante una heurística basada en palabras comunes del español.

Ejemplo de ejecución:

```bash
.venv/bin/python3 readv2.py LAB01_ICMP.pcapng
```

Resultado identificado:

```text
9: criptografia y seguridad en redes
```

### Evidencia

![Recuperación del mensaje y prueba de corrimientos](Actividad03_img/TerminalActividad3.png)

## Archivos principales

| Archivo | Descripción |
|---|---|
| `cesar.py` | Cifra un texto utilizando el algoritmo César. |
| `pingv4.py` | Envía el mensaje cifrado utilizando paquetes ICMP Echo Request en la prueba local. |
| `readv2.py` | Lee la captura, reconstruye el mensaje y prueba los 26 corrimientos César. |
| `LAB01_ICMP.pcapng` | Captura de tráfico utilizada para validar las actividades 2 y 3. |

## Flujo realizado

```text
Texto original
      |
      v
   cesar.py
      |
      v
Texto cifrado
      |
      v
  pingv4.py
      |
      v
Paquetes ICMP
      |
      v
   Wireshark
      |
      v
LAB01_ICMP.pcapng
      |
      v
  readv2.py
      |
      v
Texto recuperado
```