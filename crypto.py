def cifrar_cesar(texto, desplazamiento):

    # Se va formando el texto cifrado
    resultado = ""

    # Va letra por letra del mensaje

    for letra in texto:

        if letra.isalpha():

            mayuscula = letra.isupper()

            letra = letra.upper()

            # Letrav en numero ASCII
            posicion = ord(letra) - ord("A")

            nueva_posicion = (posicion + desplazamiento) % 26

            nueva_letra = chr(nueva_posicion + ord("A"))

            if not mayuscula:
                nueva_letra = nueva_letra.lower()

            resultado += nueva_letra

        else:
            resultado += letra

    return resultado



mensaje = "HACKER"

print(cifrar_cesar(mensaje, 3))