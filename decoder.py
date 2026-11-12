
import wave
from crypto import descifrar_cesar

# PARTE 1: Abrir el audio con el mensaje oculto
with wave.open("audio/audio_oculto.wav", "rb") as audio:
    frames = audio.readframes(audio.getnframes())

datos = list(frames)

# PARTE 2: Recuperar el mensaje mediante LSB
mensaje_bytes = bytearray()
bits = ""
delimitador_encontrado = False

for dato in datos:
    bits += str(dato & 1)

    if len(bits) == 8:
        # Reconstruimos el byte original
        mensaje_bytes.append(int(bits, 2))
        bits = ""

        # Comprobamos si encontramos el delimitador
        if mensaje_bytes.endswith(b"###"):
            mensaje_bytes = mensaje_bytes[:-3]
            delimitador_encontrado = True
            break

if not delimitador_encontrado:
    print("Error: No se encontró el delimitador ###.")
    exit()

# Convertimos todos los bytes a texto UTF-8
try:
    mensaje = mensaje_bytes.decode("utf-8")
except UnicodeDecodeError:
    print("Error: No se pudo decodificar el mensaje en UTF-8.")
    exit()

# PARTE 3: Descifrado César
print("\n===== DECODIFICACIÓN =====")
print("Mensaje cifrado recuperado:", mensaje)

desplazamiento = int(input(
    "Ingrese el desplazamiento utilizado para cifrar: "
))

mensaje_original = descifrar_cesar(mensaje, desplazamiento)

print("\n===== RESULTADO FINAL =====")
print("Mensaje descifrado:", mensaje_original)
