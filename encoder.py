import wave

def texto_a_bits(texto):
    mensaje_bytes = texto.encode()
    
    bits = ""

    for byte in mensaje_bytes:
        bits += format(byte, "08b")

    return bits

# --- NUEVA FUNCIÓN DE VALIDACIÓN PARA LA VERSIÓN 2.2 ---

def validar_capacidad_audio(ruta_audio, mensaje_binario):
    """
    Verifica si el audio WAV tiene capacidad suficiente
    para ocultar todos los bits del mensaje.
    """
    with wave.open(ruta_audio, "rb") as audio:
        capacidad_bits = (
            audio.getnframes()
            * audio.getnchannels()
            * audio.getsampwidth()
        )

    bits_necesarios = len(mensaje_binario)

    print("[*] Analizando capacidad del audio...")
    print(f"[*] Bits necesarios: {bits_necesarios}")
    print(f"[*] Capacidad máxima del audio: {capacidad_bits} bits")

    if bits_necesarios > capacidad_bits:
        print("[-] Error: El mensaje es demasiado grande.")
        return False

    print("[+] Capacidad verificada: El mensaje cabe perfectamente.")
    return True
