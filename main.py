# 26-27 Junio 2026



#  PARTE 1: LECTURA DE AUDIO :P


import wave
from crypto import cifrar_cesar
from encoder import validar_capacidad_audio
from encoder import texto_a_bits

# Abrir el archivo de audio
audio = wave.open("audio/audio_original.wav", "rb")

print("===== INFORMACIÓN DEL AUDIO =====")
print("Canales:", audio.getnchannels())
print("Frecuencia:", audio.getframerate(), "Hz")
print("Número de frames:", audio.getnframes())
print("Bytes por muestra:", audio.getsampwidth())

duracion = audio.getnframes() / audio.getframerate()
print("Duración:", round(duracion, 2), "segundos")

# Leer todas las muestras del audio
frames = audio.readframes(audio.getnframes())

# Convertir los bytes en una lista de numeros
datos = list(frames)

print("\nPrimeros 20 números:")
print(datos[:20])


print("\nCantidad de bytes leídos:", len(frames))


# Aquí se termina de usar el archivo de audio :D 

# ---------------------------------------------

# PARTE 2: CONVERSION DEL MENSAJE 

# Esta parte la decidí hacer a mano, tipo la 
# cpmversión del mensaje la palabra HACKER, 
# primero separé cada letra y las busqué en el
# código ASCII, y de ahí lo pasé a binario :))
#
# Finalmente me quedó así
# H = 01001000
# A = 01000001
# C = 01000011
# K = 01001011
# E = 01000101
# R = 01010010
# Fue sencillo la verdad, pero prosigo...

# ---------------------------------------------

# PARTE 3: UNIR PARTES
#
# Primero arriba agregué el por así decirlo
# traductor de texto a ascii a binario


# A continuación pongo un mensaje que quiero ocultar
# y con la función que ya hice pues lo pasa a binario

mensaje = input("Ingrese el mensaje que desea ocultar: ")

# --- LO NUEVO (Versión 2.1): Cifrado César ---
# Pedimos el desplazamiento y ciframos tu mensaje antes de ocultarlo
desplazamiento = int(input("Ingrese el desplazamiento para el cifrado César (ej. 3): "))
mensaje_cifrado = cifrar_cesar(mensaje, desplazamiento)
print("Mensaje cifrado:", mensaje_cifrado)

# Añadimos tu delimitador clásico al mensaje ya cifrado
mensaje_cifrado += "###"

bits = texto_a_bits(mensaje_cifrado)

# --- LO NUEVO (Versión 2.2): Validación de capacidad ---
# Verificamos si el audio tiene campo suficiente antes de modificar los datos
if not validar_capacidad_audio("audio/audio_original.wav", bits):
    print("[-] Operación cancelada: El mensaje es demasiado grande para este audio.")
    exit()

datos_modificados = datos.copy()

# print(bits)  <-- Lo puse en comentario para limpiar un poco la pantalla, 
#                     pero si quieres ver los bits puedes descomentarlo cuando quieras :P
print("Cantidad de bits:", len(bits))

# Lo que acabo de hacer es para que cuente cuantos
# bits exactamente va a esconder para saber cuantos
# bytes va a ocupar :D





# Creo un ciclo que va a observar nda más
# y python relaciona bit 1 con byte 1

#Pd: lo modifiqué para que cree una copia por si
# algo sale mal, puse finalmente lo del cambio del
# ultimo bit :)))

for i in range(len(bits)):
    if bits[i] == "0":
        datos_modificados[i] = datos[i] & 254
    else:
        datos_modificados[i] = datos[i] | 1

# Con esto ahora veremos los primeros 10 bytes
# antes y después de cambiarlos.

print("Antes:", datos[:10])
print("Después:", datos_modificados[:10])

# Crear un archivo WAV nuevo, con el menaje escondido
nuevo_audio = wave.open("audio/audio_oculto.wav", "wb")

# Copiar la configuraci´n del audio original
nuevo_audio.setparams(audio.getparams())

# Escribir los nuevos bytes
nuevo_audio.writeframes(bytes(datos_modificados))

# Cerrar el archivo
nuevo_audio.close()

print("Audio con mensaje oculto creado correctamente:")