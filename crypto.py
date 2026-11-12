
# CIFRADO CÉSAR - STEGAUDIO

def cifrar_cesar(texto, desplazamiento):
    resultado = ""

    for letra in texto:
        if ("A" <= letra <= "Z") or ("a" <= letra <= "z"):
            mayuscula = letra.isupper()
            letra = letra.upper()

            posicion = ord(letra) - ord("A")
            nueva_posicion = (posicion + desplazamiento) % 26
            nueva_letra = chr(nueva_posicion + ord("A"))

            if not mayuscula:
                nueva_letra = nueva_letra.lower()

            resultado += nueva_letra
        else:
            resultado += letra

    return resultado


# DESCIFRADO CÉSAR
def descifrar_cesar(texto, desplazamiento):
    return cifrar_cesar(texto, -desplazamiento)


# PRUEBA INDIVIDUAL
if __name__ == "__main__":
    mensaje = "HACKER"
    cifrado = cifrar_cesar(mensaje, 3)

    print("Original:", mensaje)
    print("Cifrado:", cifrado)
    print("Descifrado:", descifrar_cesar(cifrado, 3))
