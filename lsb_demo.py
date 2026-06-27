# Bytes simulados de un audio (priueba)
audio = [30, 1, 121, 2]

#Bits que quiero ocultar
mensaje = "1011"

print("Audio original:")
print(audio)

for i in range(len(mensaje)):
    bit = int(mensaje[i])
    if bit == 0:
        audio[i] = audio[i] & 254
    else:
        audio[i] = audio[i] | 1

print("\nAudio modificado:")
print(audio)