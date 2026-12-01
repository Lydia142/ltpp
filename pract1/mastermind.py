import random

# Definimos la función principal del juego para cumplir con lo exigido
def jugar():
    # 1. Generar aleatoriamente una lista de 5 enteros en el rango [1, 10]
    # Creamos una lista vacía y un contador para iterar 5 veces
    secreto = []
    i = 0
    while i < 5:
        # Añadimos un número aleatorio entre 1 y 10 a la lista secreta con el comando [random.randint(1, 10)]
        secreto = secreto + [random.randint(1, 10)]
        i = i + 1

    print("Hola campeón. Vamos a jugar.")
    print("Déjame que piense ... mmmm ... ya he elegido la lista de números")

    intentos = 0
    ganado = False

    # 2. Bucle principal del juego: se repite hasta que el usuario acierte la combinación
    while not ganado:
        # Capturamos la entrada del usuario como una cadena de texto (str)
        entrada = input("Adivínala: ")
        
        # Comprobamos si pide las respuestas
        if entrada == "respuestas":
            print("Mi respuesta es: La solución es", secreto)
            continue # Salta a la siguiente iteración del bucle sin sumar intentos
            
        # Procesamos la entrada del usuario sin usar la función split()
        # Recorremos el texto carácter a carácter para extraer los números manualmente
        intento_actual = []
        num_actual = ""
        j = 0
        while j < len(entrada):
            caracter = entrada[j]
            # Si el carácter es un dígito del '0' al '9', lo acumulamos
            if caracter >= '0' and caracter <= '9':
                num_actual = num_actual + caracter
            else:
                # Si encontramos un separador (espacio, coma, corchete), guardamos el número si lo hay
                if num_actual != "":
                    intento_actual = intento_actual + [int(num_actual)]
                    num_actual = ""
            j = j + 1
        # Por si el último número no tiene separador al final
        if num_actual != "":
            intento_actual = intento_actual + [int(num_actual)]
            
        # Validar estrictamente que se han introducido exactamente 5 números
        if len(intento_actual) != 5:
            print("Por favor, introduce una lista válida con 5 números (ejemplo: [1,2,3,4,5])")
            continue

        # Si la entrada es correcta, sumamos 1 al contador de intentos
        intentos = intentos + 1
        
        # 3. Calcular la respuesta indicando aciertos exactos con 1 y fallos con 0
        respuesta_juego = []
        aciertos_totales = 0
        k = 0
        while k < 5:
            # Comparamos posición a posición el intento del usuario con la lista secreta
            if intento_actual[k] == secreto[k]:
                respuesta_juego = respuesta_juego + [1]
                aciertos_totales = aciertos_totales + 1
            else:
                respuesta_juego = respuesta_juego + [0]
            k = k + 1
            
        print("Mi respuesta es:", respuesta_juego)
        
        # 4. Comprobar condición de victoria
        if aciertos_totales == 5:
            print("Muy bien!!! Ganaste!!! Has usado", intentos, "intentos.")
            ganado = True

# Bloque estándar de ejecución: llama a la función principal si se ejecuta este archivo directamente
if __name__ == "__main__":
    jugar()
