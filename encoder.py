def texto_a_bits(texto):
    mensaje_bytes = texto.encode()

    bits = ""

    for byte in mensaje_bytes:
        bits += format(byte, "08b")

    return bits