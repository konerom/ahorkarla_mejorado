import random

lista_palabras = ["python",
                    "programacion", "dessarrollo", "juego", "ahorcado", "computadora", "algoritmo"]

palabra_secreta = random.choice(lista_palabras)
intentos = len(palabra_secreta)

print("Bienvenido al juego del ahorcado!")
print(f"Tienes {intentos} vidas")

while intentos > 0:
    letra = input("Adivina una letra: ")

    if letra in palabra_secreta:
        print(f"¡Bien hecho! La letra '{letra}' está en la palabra.")
        print(' '.join([c if c in letra else '_' for c in palabra_secreta]))
    else:
        intentos -= 1
        print(f"Lo siento, la letra '{letra}' no está en la palabra. Te quedan {intentos} vidas.")

    if all(c in letra for c in palabra_secreta):
        print(f"¡Felicidades! Has adivinado la palabra '{palabra_secreta}' correctamente.")
        break