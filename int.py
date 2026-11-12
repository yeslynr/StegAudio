"""StegAudio v2.4: interfaz gráfica para una demostración de LSB en WAV."""

import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
import wave
import winsound  # Disponible en Windows

from crypto import cifrar_cesar, descifrar_cesar
from encoder import texto_a_bits, validar_capacidad_audio


# Rutas y colores
CARPETA_PROYECTO = Path(__file__).resolve().parent
ARCHIVO_OCULTO = CARPETA_PROYECTO / "audio" / "audio_oculto.wav"
FONDO = "#0B1220"
TARJETA = "#172235"
CAMPO = "#23324A"
TEXTO = "#F5F7FC"
SECUNDARIO = "#AABAD2"
AZUL = "#477CDE"

ventana = tk.Tk()
ventana.title("StegAudio | v2.4")
ventana.geometry("900x800")
ventana.minsize(820, 750)
ventana.configure(bg=FONDO)

ruta_audio = tk.StringVar()
estado = tk.StringVar(value="Listo para iniciar una demostración.")
nombre_audio = tk.StringVar(value="Ningún archivo seleccionado")
detalles_audio = tk.StringVar(value="Seleccioná un archivo WAV PCM de 16 bits")



def mostrar_resultado(texto):
    salida.config(state="normal")
    salida.delete("1.0", "end")
    salida.insert("1.0", texto)
    salida.config(state="disabled")

    # Indicador visual del resultado
    if texto.startswith("Mensaje recuperado:"):
        indicador_resultado.config(
            text="●  MENSAJE RECUPERADO",
            fg="#4ADE80"
        )
    elif texto.startswith("Mensaje ocultado correctamente."):
        indicador_resultado.config(
            text="●  MENSAJE OCULTADO",
            fg="#4ADE80"
        )
    else:
        indicador_resultado.config(
            text="●  ESPERANDO OPERACIÓN",
            fg=SECUNDARIO
        )



def seleccionar_audio():
    ruta = filedialog.askopenfilename(
        title="Seleccionar audio WAV",
        filetypes=[("Archivos WAV", "*.wav")],
    )
    if not ruta:
        return

    ruta_audio.set(ruta)
    nombre_audio.set(Path(ruta).name)
    try:
        with wave.open(ruta, "rb") as audio:
            duracion = audio.getnframes() / audio.getframerate()
            detalles_audio.set(
                f"{duracion:.1f} s  ·  {audio.getframerate()} Hz  ·  "
                f"{audio.getnchannels()} canal(es)  ·  "
                f"{audio.getsampwidth() * 8} bits"
            )
    except (OSError, wave.Error, ZeroDivisionError):
        detalles_audio.set("No se pudo leer la información del archivo")
    estado.set("Audio seleccionado. Ya podés ocultar un mensaje.")


def obtener_clave():
    try:
        return int(entrada_clave.get())
    except ValueError as exc:
        raise ValueError("El desplazamiento César debe ser un número entero.") from exc


def ocultar_mensaje():
    ruta = Path(ruta_audio.get()) if ruta_audio.get() else None
    texto = entrada_mensaje.get("1.0", "end-1c")

    if ruta is None or not ruta.is_file():
        messagebox.showwarning("Falta el audio", "Seleccioná un archivo WAV original.")
        return
    if ruta.resolve() == ARCHIVO_OCULTO.resolve():
        messagebox.showerror("Archivo incorrecto", "Seleccioná el audio original, no el oculto.")
        return
    if not texto.strip():
        messagebox.showwarning("Falta el mensaje", "Escribí un mensaje para ocultar.")
        return

    try:
        clave = obtener_clave()
        cifrado = cifrar_cesar(texto, clave)
        if "###" in cifrado:
            raise ValueError("El mensaje no puede contener la secuencia ###.")

        bits = texto_a_bits(cifrado + "###")
        if not validar_capacidad_audio(str(ruta), bits):
            raise ValueError("El mensaje excede la capacidad del audio.")

        with wave.open(str(ruta), "rb") as audio:
            if audio.getsampwidth() != 2 or audio.getcomptype() != "NONE":
                raise ValueError("Usá un WAV PCM sin comprimir de 16 bits.")
            parametros = audio.getparams()
            datos = bytearray(audio.readframes(audio.getnframes()))

        if len(bits) > len(datos):
            raise ValueError("El mensaje no cabe en los bytes del archivo.")

        for i, bit in enumerate(bits):
            datos[i] = (datos[i] & 0xFE) | int(bit)

        ARCHIVO_OCULTO.parent.mkdir(parents=True, exist_ok=True)
        with wave.open(str(ARCHIVO_OCULTO), "wb") as audio:
            audio.setparams(parametros)
            audio.writeframes(datos)

        mostrar_resultado(
            f"Mensaje ocultado correctamente.\n"
            f"Archivo generado: {ARCHIVO_OCULTO.name}\n"
            f"Bits insertados: {len(bits)}"
        )
        estado.set("Mensaje insertado mediante LSB. Podés reproducir ambos audios.")
    except (ValueError, OSError, wave.Error) as exc:
        messagebox.showerror("No se pudo ocultar", str(exc))
        estado.set("No se completó la operación de ocultamiento.")


def recuperar_mensaje():
    if not ARCHIVO_OCULTO.is_file():
        messagebox.showwarning("Falta el audio", "Primero generá audio_oculto.wav.")
        return

    try:
        clave = obtener_clave()
        with wave.open(str(ARCHIVO_OCULTO), "rb") as audio:
            datos = audio.readframes(audio.getnframes())

        mensaje_bytes = bytearray()
        acumulador = 0
        cantidad_bits = 0
        encontrado = False

        for dato in datos:
            acumulador = (acumulador << 1) | (dato & 1)
            cantidad_bits += 1
            if cantidad_bits == 8:
                mensaje_bytes.append(acumulador)
                acumulador = 0
                cantidad_bits = 0
                if mensaje_bytes.endswith(b"###"):
                    encontrado = True
                    break

        if not encontrado:
            raise ValueError("No se encontró el delimitador del mensaje (###).")

        cifrado = mensaje_bytes[:-3].decode("utf-8")
        mensaje_original = descifrar_cesar(cifrado, clave)
        mostrar_resultado(f"Mensaje recuperado:\n{mensaje_original}")
        estado.set("Mensaje extraído y descifrado correctamente.")
    except (ValueError, OSError, wave.Error, UnicodeDecodeError) as exc:
        messagebox.showerror("No se pudo recuperar", str(exc))
        estado.set("No se completó la recuperación.")

def reproducir_audio(ruta):
    if not ruta or not Path(ruta).is_file():
        messagebox.showwarning("Archivo no encontrado", "No se encontró el audio solicitado.")
        return
    try:
        winsound.PlaySound(
            str(ruta), winsound.SND_FILENAME | winsound.SND_ASYNC
        )
        estado.set(f"Reproduciendo: {Path(ruta).name}")
    except RuntimeError as exc:
        messagebox.showerror("Error de reproducción", str(exc))


def detener_audio():
    winsound.PlaySound(None, 0)
    estado.set("Reproducción detenida.")


def cerrar():
    detener_audio()
    ventana.destroy()


def etiqueta(padre, texto, *, size=10, color=TEXTO, bold=False):
    return tk.Label(
        padre, text=texto, bg=padre.cget("bg"), fg=color,
        font=("Segoe UI", size, "bold" if bold else "normal"),
        anchor="w",
    )


def boton(padre, texto, accion, *, fondo=CAMPO, ancho=19):
    return tk.Button(
        padre, text=texto, command=accion, bg=fondo, fg=TEXTO,
        activebackground=AZUL, activeforeground="white", relief="flat",
        font=("Segoe UI", 10, "bold"), width=ancho, padx=6, pady=9,
        cursor="hand2",
    )


# Diseño

contenido = tk.Frame(ventana, bg=FONDO)
contenido.pack(fill="both", expand=True, padx=24, pady=18)

cabecera = tk.Frame(contenido, bg=FONDO)
cabecera.pack(fill="x", pady=(0, 12))

etiqueta(cabecera, "StegAudio", size=26, bold=True).pack(side="left")
etiqueta(cabecera, "v2.4 · Demostración LSB", color=SECUNDARIO).pack(
    side="right", pady=13
)

seccion_archivo = tk.Frame(contenido, bg=TARJETA, padx=17, pady=13)
seccion_archivo.pack(fill="x", pady=(0, 8))
etiqueta(seccion_archivo, "01  ·  ARCHIVO DE AUDIO", bold=True).pack(anchor="w")

fila_archivo = tk.Frame(seccion_archivo, bg=TARJETA)
fila_archivo.pack(fill="x", pady=(10, 0))

texto_archivo = tk.Frame(fila_archivo, bg=TARJETA)
texto_archivo.pack(side="left", fill="x", expand=True)
tk.Label(texto_archivo, textvariable=nombre_audio, bg=TARJETA,
         fg=TEXTO, font=("Segoe UI", 11, "bold"), anchor="w").pack(fill="x")
tk.Label(texto_archivo, textvariable=detalles_audio, bg=TARJETA,
         fg=SECUNDARIO, font=("Segoe UI", 9), anchor="w").pack(fill="x")
boton(fila_archivo, "Seleccionar WAV", seleccionar_audio, ancho=17).pack(side="right")

seccion_mensaje = tk.Frame(contenido, bg=TARJETA, padx=17, pady=13)
seccion_mensaje.pack(fill="x", pady=(0, 12))
etiqueta(seccion_mensaje, "02  ·  MENSAJE Y CIFRADO", bold=True).pack(anchor="w")

entrada_mensaje = tk.Text(
    seccion_mensaje, height=3, bg=CAMPO, fg=TEXTO, insertbackground=TEXTO,
    selectbackground=AZUL, relief="flat", padx=12, pady=9,
    font=("Segoe UI", 11), wrap="word",
)
entrada_mensaje.pack(fill="x", pady=(9, 10))

fila_clave = tk.Frame(seccion_mensaje, bg=TARJETA)
fila_clave.pack(fill="x")
etiqueta(fila_clave, "Desplazamiento César (demostrativo):", color=SECUNDARIO).pack(
    side="left"
)
entrada_clave = tk.Entry(
    fila_clave, width=8, justify="center", bg=CAMPO, fg=TEXTO,
    insertbackground=TEXTO, relief="flat", font=("Segoe UI", 11),
)
entrada_clave.insert(0, "3")
entrada_clave.pack(side="left", padx=12, ipady=6)
fila_acciones = tk.Frame(contenido, bg=FONDO)
fila_acciones.pack(fill="x", pady=(0, 13))
boton(fila_acciones, "Ocultar mensaje", ocultar_mensaje, fondo=AZUL, ancho=23).pack(
    side="left", padx=(0, 10)
)
boton(fila_acciones, "Recuperar mensaje", recuperar_mensaje, ancho=23).pack(
    side="left"
)

seccion_audio = tk.Frame(contenido, bg=TARJETA, padx=17, pady=13)
seccion_audio.pack(fill="x", pady=(0, 8))
etiqueta(seccion_audio, "03  ·  COMPARACIÓN AUDITIVA", bold=True).pack(anchor="w")
fila_reproduccion = tk.Frame(seccion_audio, bg=TARJETA)
fila_reproduccion.pack(fill="x", pady=(9, 0))
boton(
    fila_reproduccion, "▶  Original",
    lambda: reproducir_audio(ruta_audio.get()), ancho=19,
).pack(side="left", padx=(0, 8))
boton(
    fila_reproduccion, "▶  Con mensaje",
    lambda: reproducir_audio(ARCHIVO_OCULTO), ancho=19,
).pack(side="left", padx=(0, 8))
boton(fila_reproduccion, "■  Detener", detener_audio, ancho=14).pack(side="left")


# RESULTADO


seccion_resultado = tk.Frame(
    contenido,
    bg=TARJETA,
    padx=18,
    pady=14
)

# Reservamos espacio para el panel inferior
seccion_resultado.pack(
    side="bottom",
    fill="both",
    expand=True,
    pady=(0, 10)
)

# Encabezado
fila_resultado = tk.Frame(
    seccion_resultado,
    bg=TARJETA
)
fila_resultado.pack(fill="x", pady=(0, 10))

etiqueta(
    fila_resultado,
    "04  ·  RESULTADO",
    size=11,
    bold=True
).pack(side="left")

indicador_resultado = tk.Label(
    fila_resultado,
    text="●  ESPERANDO OPERACIÓN",
    bg=TARJETA,
    fg=SECUNDARIO,
    font=("Segoe UI", 9, "bold")
)
indicador_resultado.pack(side="right")

# Panel interior
panel_resultado = tk.Frame(
    seccion_resultado,
    bg=CAMPO,
    padx=12,
    pady=10
)
panel_resultado.pack(fill="both", expand=True)

# Barra de desplazamiento oscura
scroll_resultado = tk.Scrollbar(
    panel_resultado,
    bg=CAMPO,
    troughcolor=TARJETA,
    activebackground=AZUL,
    relief="flat",
    bd=0,
    width=10
)
scroll_resultado.pack(side="right", fill="y")

# Área donde aparece el mensaje
salida = tk.Text(
    panel_resultado,
    height=6,
    bg=CAMPO,
    fg=TEXTO,
    relief="flat",
    bd=0,
    font=("Segoe UI", 11),
    wrap="word",
    padx=10,
    pady=8,
    spacing1=3,
    spacing3=4,
    state="disabled",
    yscrollcommand=scroll_resultado.set
)

salida.pack(
    side="left",
    fill="both",
    expand=True
)

scroll_resultado.config(command=salida.yview)


mostrar_resultado("Seleccioná un audio y escribí un mensaje para comenzar.")

pie = tk.Label(
    ventana, textvariable=estado, bg=FONDO, fg=SECUNDARIO,
    font=("Segoe UI", 9), anchor="w",
)
pie.pack(fill="x", padx=24, pady=(0, 12))

ventana.protocol("WM_DELETE_WINDOW", cerrar)
ventana.mainloop()