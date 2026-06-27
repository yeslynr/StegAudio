import wave

# Abre el audio con el mensaje
audio = wave.open("audio/audio_oculto.wav", "rb")

# Lee los bytes :3
frames = audio.readframes(audio.getnframes())
datos = list(frames)

# Cierra el archivo
audio.close()

# Recupera los primeros 48 bits y los imprime
bits = ""

for i in range(48):
    bits += str(datos[i] & 1)

print(bits)


# Los 48 bits los pasamos a texto
mensaje = ""

for i in range(0, len(bits), 8):
    byte = bits[i:i+8]
    caracter = chr(int(byte, 2))
    mensaje += caracter

print("Mensaje oculto:", mensaje)