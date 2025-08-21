import pyttsx3
import random

engine = pyttsx3.init()
engine.setProperty("rate", 150)
engine.setProperty("volume", 1.0)
voices = engine.getProperty("voices")

def voz(texto, voz_id):
    engine.setProperty("voice", voz_id)
    engine.say(texto)
    engine.runAndWait()

print("Estoy pensando en un número entre 1 y 10...")
voz("Bienvenido al juego de adivinar el número. Estoy pensando en un número entre uno y diez. Adivina cuál es", voices[0].id)

numero = random.randint(1, 10)
intentos = 0

while True:
    voz("Intenta adivinar el número", voices[1 % len(voices)].id)  # Cambia la voz
    intento = int(input("Tu número: "))
    intentos += 1

    if intento < numero:
        print("muy bajo.")
        voz("Muy bajo", voices[2 % len(voices)].id)
    elif intento > numero:
        print("muy alto.")
        voz("Muy alto", voices[3 % len(voices)].id)
    else:
        print(f"El número era {numero}.")
        voz(f"¡Ese es el número en el que pensé! Adivinaste en {intentos} intentos, ¡felicidades!", voices[0].id)
        break

engine.setProperty("voice", voices[0].id)

engine.say("Hola a todos, como están ? ")
engine.runAndWait()
