StegAudio: Esteganografía en Audio LSB y Criptografía
StegAudio es una herramienta ligera y segura de ciberseguridad desarrollada
en Python. Proporciona un mecanismo de seguridad de doble capa al combinar
el cifrado por desplazamiento César con la manipulación de bits menos 
significativo (LSB) en contenedores de audio en formato WAV sin compresión (.wav)

El objetivo principal de StegAudio es lograr el intercambio encubierto de
dato: cifrar la información de texto plano y, simultáneamente, ocultar la
existencia misma de la transmisión sin introducir distorsiones perceptibles
en el audio.

📌Aquitectura y Flujo del Sistema
El flujo de ocultamiento de datos
sigue una arquitectura modular y de ingeniería defensiva:

+-------------------+      +---------------------+      +------------------------+
| Mensaje en Texto  | ---> |   Cifrado César     | ---> | Delimitador de Término |
|      Plano        |      |    (Clave $k$)      |      |         (###)          |
+-------------------+      +---------------------+      +------------------------+
                                                                   |
                                                                   v
+-------------------+      +---------------------+      +------------------------+
| Archivo WAV de    | <--- |   Inserción de Bits | <--- | Validación Preventiva  |
| Salida (Oculto)   |      |   LSB (& 254 / | 1) |      | Capacidad (Bits/Frames)|
+-------------------+      +---------------------+      +------------------------+


