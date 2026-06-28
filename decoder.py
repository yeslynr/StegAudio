import wave

# Abre el audio con el mensaje
audio = wave.open("audio/audio_oculto.wav", "rb")

# Lee los bytes :3
frames = audio.readframes(audio.getnframes())
datos = list(frames)

# Cierra el archivo
audio.close()

# Recupera los bits y los imprime

mensaje = ""
bits = ""

for i in range(len(datos)):
     
     bits += str(datos[i] & 1)

     if len(bits) == 8:
         
         caracter = chr(int(bits, 2))
         mensaje += caracter

         bits = ""
         # Si se encuentra ### termina
         if mensaje.endswith("###"):
          mensaje = mensaje[:-3]
          break

print("Mensaje oculto:", mensaje)