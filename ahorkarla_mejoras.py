import random

# Lista de palabras corregida
lista_palabras = ["python", "programacion", "desarrollo", "juego", "ahorcado", "computadora", "algoritmo"]

# Elección aleatoria de palabra
palabra_secreta = random.choice(lista_palabras)

# Conjunto para guardar letras adivinadas
letras_adivinadas = set()

# Número de intentos igual a longitud de la palabra
intentos = len(palabra_secreta)

print("Bienvenido al juego del ahorcado!")
print(f"Tienes {intentos} vidas para adivinar la palabra.")

# Bucle principal del juego
while intentos > 0:
    # Mostrar el estado actual de la palabra
    estado_palabra = ' '.join([letra if letra in letras_adivinadas else '_' for letra in palabra_secreta])
    print(estado_palabra)

    # Verificar si el jugador ha ganado por letras
    if all(letra in letras_adivinadas for letra in palabra_secreta):
        print(f"¡Felicidades! Has adivinado la palabra '{palabra_secreta}' correctamente.")
        break

    # Solicitar letra o palabra al usuario
    entrada = input("Adivina una letra o la palabra completa: ").lower()

    # Validación de entrada
    if not entrada.isalpha():
        print("Por favor, ingresa solo letras.")
        continue

    # Si el jugador adivina la palabra completa
    if len(entrada) > 1:
        if entrada == palabra_secreta:
            print(f"¡Felicidades! Has adivinado la palabra completa '{palabra_secreta}'.")
            break
        else:
            intentos -= 1
            print(f"La palabra '{entrada}' no es correcta. Te quedan {intentos} vidas.")
            continue

    # Si el jugador ingresa una sola letra
    if entrada in letras_adivinadas:
        print("Ya habías intentado esa letra.")
        continue

    letras_adivinadas.add(entrada)

    if entrada in palabra_secreta:
        print(f"¡Bien hecho! La letra '{entrada}' está en la palabra.")
    else:
        intentos -= 1
        print(f"La letra '{entrada}' no está en la palabra. Te quedan {intentos} vidas.")

# Si se acaban los intentos
if intentos == 0:
    print(f"Has perdido, loser. La palabra era: '{palabra_secreta}'.")
