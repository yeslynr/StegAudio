
import tkinter as tk
import wave
import winsound
from tkinter import messagebox
from crypto import cifrar_cesar, descifrar_cesar
from encoder import texto_a_bits, validar_capacidad_audio

from tkinter import filedialog
from pathlib import Path


# PARTE 1: Crear la ventana principal
ventana = tk.Tk()
ventana.title("StegAudio | v2.3")
ventana.geometry("600x700")
ventana.configure(bg="#101827")
ventana.resizable(False, False)

# PARTE 2: Título y descripción
titulo = tk.Label(
    ventana,
    text="StegAudio",
    font=("Segoe UI", 26, "bold"),
    fg="#FFFFFF",
    bg="#101827"
)
titulo.pack(pady=(25, 5))

descripcion = tk.Label(
    ventana,
    text="Esteganografía de audio mediante LSB",
    font=("Segoe UI", 11),
    fg="#A9BAD6",
    bg="#101827"
)
descripcion.pack(pady=(0, 25))


# Seleccionar archivo WAV

ruta_audio = tk.StringVar()


def seleccionar_audio():
    ruta = filedialog.askopenfilename(
        title="Seleccionar archivo WAV",
        filetypes=[("Archivos WAV", "*.wav")]
    )

    if ruta:
        ruta_audio.set(ruta)
        archivo_seleccionado.config(
            text=Path(ruta).name
        )

    
# Ocultar mensaje mediante LSB

def ocultar_mensaje():

    # Obtener los datos de la interfaz
    ruta = ruta_audio.get()
    texto = mensaje.get("1.0", "end-1c")

    if not ruta:
        messagebox.showwarning(
            "Atención",
            "Primero seleccioná un archivo WAV."
        )
        return

    if not texto.strip():
        messagebox.showwarning(
            "Atención",
            "Ingresá un mensaje para ocultar."
        )
        return

    try:
        # Obtener el desplazamiento César
        clave = int(desplazamiento.get())

        # Cifrar el mensaje
        mensaje_cifrado = cifrar_cesar(texto, clave)

        # Evitar conflictos con el delimitador
        if "###" in mensaje_cifrado:
            messagebox.showerror(
                "Error",
                "El mensaje no puede contener ###."
            )
            return

        # Convertir el mensaje a binario
        bits = texto_a_bits(mensaje_cifrado + "###")

        # Verificar capacidad del audio
        if not validar_capacidad_audio(ruta, bits):
            messagebox.showerror(
                "Error",
                "El mensaje es demasiado grande."
            )
            return

        # Leer el archivo WAV
        with wave.open(ruta, "rb") as audio:
            parametros = audio.getparams()
            datos = bytearray(
                audio.readframes(audio.getnframes())
            )

        # Ocultar un bit en cada byte
        for i, bit in enumerate(bits):
            datos[i] = (datos[i] & 254) | int(bit)

        # Guardar en la carpeta audio del proyecto
        destino = (
            Path(__file__).resolve().parent
            / "audio"
            / "audio_oculto.wav"
        )

        # Proteger el archivo de entrada
        if Path(ruta).resolve() == destino.resolve():
            messagebox.showerror(
                "Error",
                "Seleccioná el audio original, no el de salida."
            )
            return

        with wave.open(str(destino), "wb") as salida:
            salida.setparams(parametros)
            salida.writeframes(datos)

        messagebox.showinfo(
            "Operación exitosa",
            "El mensaje se ocultó correctamente.\n"
            "Archivo: audio_oculto.wav"
        )

    except (ValueError, OSError, wave.Error) as error:
        messagebox.showerror(
            "Error",
            str(error)
        )

    if ruta:
        ruta_audio.set(ruta)
        archivo_seleccionado.config(
            text=Path(ruta).name
        )
        

# Recuperar mensaje oculto mediante LSB

def recuperar_mensaje():

    ruta = (
        Path(__file__).resolve().parent
        / "audio"
        / "audio_oculto.wav"
    )

    if not ruta.exists():
        messagebox.showerror(
            "Error",
            "No existe un audio con mensaje oculto."
        )
        return

    try:
        clave = int(desplazamiento.get())

        with wave.open(str(ruta), "rb") as audio:
            datos = audio.readframes(audio.getnframes())

        mensaje_bytes = bytearray()
        bits = ""

        for dato in datos:
            bits += str(dato & 1)

            if len(bits) == 8:
                mensaje_bytes.append(int(bits, 2))
                bits = ""

                if mensaje_bytes.endswith(b"###"):
                    mensaje_bytes = mensaje_bytes[:-3]
                    break
        else:
            messagebox.showerror(
                "Error",
                "No se encontró el mensaje oculto."
            )
            return

        mensaje_cifrado = mensaje_bytes.decode("utf-8")

        mensaje_original = descifrar_cesar(
            mensaje_cifrado, clave
        )

        messagebox.showinfo(
            "Mensaje recuperado",
            mensaje_original
        )

    except (ValueError, OSError, wave.Error,
            UnicodeDecodeError) as error:
        messagebox.showerror("Error", str(error))
        
        

# PARTE 5: Reproducción de audio

def reproducir_audio(ruta):
    if not ruta.is_file():
        messagebox.showwarning(
            "Archivo no encontrado",
            "No se encontró el archivo WAV."
        )
        return

    try:
        winsound.PlaySound(
            str(ruta),
            winsound.SND_FILENAME | winsound.SND_ASYNC
        )
    except RuntimeError as error:
        messagebox.showerror(
            "Error de reproducción",
            str(error)
        )


def reproducir_original():
    ruta = ruta_audio.get()

    if not ruta:
        messagebox.showwarning(
            "Atención",
            "Primero seleccioná un audio WAV."
        )
        return

    reproducir_audio(Path(ruta))


def reproducir_oculto():
    ruta = (
        Path(__file__).resolve().parent
        / "audio"
        / "audio_oculto.wav"
    )

    reproducir_audio(ruta)


def detener_audio():
    winsound.PlaySound(None, 0)



boton_audio = tk.Button(
    ventana,
    text="Seleccionar audio WAV",
    command=seleccionar_audio,
    font=("Segoe UI", 11),
    width=25
)
boton_audio.pack(pady=(0, 8))

archivo_seleccionado = tk.Label(
    ventana,
    text="Ningún archivo seleccionado",
    font=("Segoe UI", 10),
    fg="#A9BAD6",
    bg="#101827"
)
archivo_seleccionado.pack(pady=(0, 15))


# PARTE 3: Campo para escribir el mensaje
etiqueta = tk.Label(
    ventana,
    text="Mensaje que desea ocultar:",
    fg="white",
    bg="#101827",
    font=("Segoe UI", 11)
)
etiqueta.pack()

mensaje = tk.Text(
    ventana,
    height=4,
    width=50,
    font=("Segoe UI", 11)
)
mensaje.pack(pady=10)

# PARTE 4: Campo del cifrado César
tk.Label(
    ventana,
    text="Desplazamiento César:",
    fg="white",
    bg="#101827",
    font=("Segoe UI", 11)
).pack(pady=(10, 5))

desplazamiento = tk.Entry(
    ventana,
    width=10,
    justify="center",
    font=("Segoe UI", 12)
)
desplazamiento.insert(0, "3")
desplazamiento.pack()

# PARTE 5: Botones 
boton_ocultar = tk.Button(
    ventana,
    text="Ocultar mensaje",
    command=ocultar_mensaje,
    bg="#4F8CFF",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    width=20,
    cursor="hand2"
)
boton_ocultar.pack(pady=(20, 8))

boton_recuperar = tk.Button(
    ventana,
    text="Recuperar mensaje",
    command=recuperar_mensaje,
    bg="#263B5C",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    width=20,
    cursor="hand2"
)
boton_recuperar.pack()


# Controles de reproducción

tk.Label(
    ventana,
    text="Comparación de audio",
    fg="white",
    bg="#101827",
    font=("Segoe UI", 12, "bold")
).pack(pady=(20, 10))

panel_audio = tk.Frame(
    ventana,
    bg="#101827"
)
panel_audio.pack()

boton_original = tk.Button(
    panel_audio,
    text="▶ Audio original",
    command=reproducir_original,
    bg="#263B5C",
    fg="white",
    width=20,
    font=("Segoe UI", 10),
    cursor="hand2"
)
boton_original.pack(side="left", padx=5)

boton_oculto = tk.Button(
    panel_audio,
    text="▶ Audio oculto",
    command=reproducir_oculto,
    bg="#263B5C",
    fg="white",
    width=20,
    font=("Segoe UI", 10),
    cursor="hand2"
)
boton_oculto.pack(side="left", padx=5)

boton_detener = tk.Button(
    ventana,
    text="■ Detener audio",
    command=detener_audio,
    bg="#39465C",
    fg="white",
    width=20,
    font=("Segoe UI", 10),
    cursor="hand2"
)
boton_detener.pack(pady=12)



# PARTE 6: Mantener abierta la ventana
ventana.mainloop()
