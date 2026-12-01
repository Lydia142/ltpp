import random
# CONSTANTES GLOBALES
# Lista de letras para las columnas del tablero (A hasta J)
LISTA_LETRAS = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']

# Diccionario para mapear letras a índices numéricos de la matriz (ej. 'A' -> 0)
MAP_LETRAS = { 'A':0, 'B':1, 'C':2, 'D':3, 'E':4, 'F':5, 'G':6, 'H':7, 'I':8, 'J':9 }

# 1. MODELADO DEL TABLERO
def crear_tablero():
# Crea y devuelve una matriz de 10x10 inicializada con guiones ('-').
#Representa el estado explícito del campo de batalla sin usar clases
    return [["-" for _ in range(10)] for _ in range(10)]
def imprimir_tablero(tablero, mostrar_barcos=False):
#Muestra el tablero por consola con cabeceras de letras (A-J) y filas (1-10)
 #Si mostrar_barcos es False, oculta los barcos ('B') mostrando '-' para el oponente
    print("   " + " ".join(LISTA_LETRAS))
    for i in range(10):
        fila_str = f"{i+1:2} "
        for j in range(10):
            val = tablero[i][j]
            # Ocultar barcos propios si no está activado el modo visualización
            if val == "B" and not mostrar_barcos:
                fila_str += "- "
            else:
                fila_str += f"{val} "
        print(fila_str)

# 2. CONVERSIÓN DE COORDENADAS
def coord_a_pos(texto):
  #Convierte una coordenada de interfaz de usuario (ej. 'B3') en índices de matriz (2, 1)
  # Devuelve una tupla inmutable (fila, columna) o None si el formato es inválido
    if len(texto) < 2:
        return None
    letra = texto[0].upper()
    if letra not in MAP_LETRAS:
        return None
    try:
        fila = int(texto[1:]) - 1  # Restamos 1 porque el usuario cuenta desde 1 y Python desde 0[cite: 4]
        columna = MAP_LETRAS[letra]
        if 0 <= fila < 10 and 0 <= columna < 10:
            return (fila, columna)
    except ValueError:
        return None
    return None
def pos_a_coord(i, j):
    #Operación inversa: Convierte índices de matriz (ej. 2, 1) en formato humano ('B3')
   # Útil para mostrar las jugadas del ordenador de forma comprensible
    return f"{LISTA_LETRAS[j]}{i + 1}"






# 3. POSICIONAMIENTO DE BARCOS Y REGLAS
def celda_libre(tablero, i, j):
# Verificamos si una celda y todo su perímetro inmediato (incluyendo diagonales) están libres de barcos ('B'). Obligatorio para que los barcos no se toquen.
    if not (0 <= i < 10 and 0 <= j < 10):
        return False
    # Recorremos la submatriz 3x3 alrededor de la celda (i, j)
    for r in range(i - 1, i + 2):
        for c in range(j - 1, j + 2):
            if 0 <= r < 10 and 0 <= c < 10:
                if tablero[r][c] == "B":
                    return False
    return True
def colocar_barco(tablero, n):
# Colocamos aleatoriamente un barco de tamaño 'n' en el tablero, asegurando una orientación aleatoria y respetando el margen de separación obligatorio
    colocado = False
    while not colocado:
        vertical = random.randint(0, 1)  # 0: horizontal, 1: vertical
        if vertical:
            i = random.randint(0, 10 - n)  # Evita desbordar los límites verticales
            j = random.randint(0, 9)
        else:
            i = random.randint(0, 9)
            j = random.randint(0, 10 - n)  # Evita desbordar los límites horizontales
        
        # Comprobamos que todas las celdas del barco y su perímetro están libres
        libres = True
        for k in range(n):
            ri = i + k if vertical else i
            cj = j if vertical else j + k
            if not celda_libre(tablero, ri, cj):
                libres = False
                break
        # Si están libres, se asigna la 'B' de Barco in-place
        if libres:
            for k in range(n):
                ri = i + k if vertical else i
                cj = j if vertical else j + k
                tablero[ri][cj] = "B"
            colocado = True

def inicializar_flota(tablero):
#Inicializamos la flota completa requerida: 1 de 4 celdas, 2 de 3 celdas, 3 de 2 celdas y 4 de 1 celda (10 barcos en total)
    barcos = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]
    for b in barcos:
        colocar_barco(tablero, b)

# 4. CONDICIÓN DE VICTORIA
def comprobar_victoria(tablero, marca_impacto):
#Comprobamos si se han hundido todas las casillas de barco ('B') restantes en el tablero. Si ya no quedan 'B', devuelve True (fin de partida)
    for fila in tablero:
        if "B" in fila:
            return False
    return True


# 5. BUCLE PRINCIPAL Y LÓGICA DE PARTIDA
def jugar():
    print("¡Bienvenido a Hundir la Flota!")
    # Tablero secreto del ordenador con su flota colocada
    tablero_pc = crear_tablero()
    inicializar_flota(tablero_pc)
    # Tablero de anotación del usuario (muestra disparos propios: '+' agua, 'X' tocado)
    tablero_usuario_vistas = crear_tablero()
    # Inicialización de la lista de pendientes (pdt) con las 100 tuplas
    pdt = []
    for i in range(10):
        for j in range(10):
            pdt.append((i, j))
            
    print("Voy a distribuir mis barcos")
    print("Ya está. Podemos empezar:\n")
    # Variables de estado para la estrategia de la IA
    ultimo_disparo_pc = None
    ultimo_resultado_pc = "agua"
    
    # Bucle principal de control de la partida
    while True:
        # --- TURNO DEL USUARIO ---
        print("\n--- Tu tablero de anotación ---")
        imprimir_tablero(tablero_usuario_vistas)
        jugada_str = input("Introduce tu jugada (ej. A5): ")
        coord = coord_a_pos(jugada_str)
        
        if not coord:
            print("Coordenada inválida. Prueba otra vez[cite: 7].")
            continue
            
        fi, ci = coord
        
        # Impacto en el tablero del ordenador
        if tablero_pc[fi][ci] == "B":
            print("¡Tocado! Has dado a un barco.")
            tablero_usuario_vistas[fi][ci] = "X"
            tablero_pc[fi][ci] = "X" # Marcamos como tocado en el secreto
        else:
            print("Agua. Has fallado.")
            tablero_usuario_vistas[fi][ci] = "+"
            
        # Comprobar condición de victoria del usuario (si hundió las 20 casillas)
        if comprobar_victoria(tablero_pc, "X"):
            print("\n¡ENHORABUENA! ¡Has hundido toda la flota enemiga y has ganado la partida!")
            break

        # --- TURNO DEL ORDENADOR (IA) ---
        # Modo Búsqueda/Caza: Si el último tiro dio 'Tocado', prioriza adyacencias
        if ultimo_resultado_pc == "tocado" and ultimo_disparo_pc:
            fi_p, ci_p = ultimo_disparo_pc
            candidatos = [(fi_p-1, ci_p), (fi_p+1, ci_p), (fi_p, ci_p-1), (fi_p, ci_p+1)]
            vecinos_validos = [c for c in candidatos if c in pdt]
            
            if vecinos_validos:
                p_idx = random.randint(0, len(vecinos_validos) - 1)
                i_pc, j_pc = vecinos_validos[p_idx]
                pdt.remove((i_pc, j_pc)) # Extraemos in-place de pendientes
            else:
                # Si no hay vecinos válidos, tira de forma aleatoria general
                n = len(pdt)
                p_idx = random.randint(0, n - 1)
                i_pc, j_pc = pdt.pop(p_idx)
        else:
            # Disparo aleatorio puro extrayendo de la lista 'pdt'
            n = len(pdt)
            p_idx = random.randint(0, n - 1)
            i_pc, j_pc = pdt.pop(p_idx)
            
        # Mostrar disparo del ordenador usando la función de conversión inversa
        coord_pc_str = pos_a_coord(i_pc, j_pc)
        print(f"Ahora tiro yo: {coord_pc_str}")
        
        res_pc = input("¿Cómo ha resultado mi disparo (A: agua, T: tocado, H: hundido)?: ").strip().upper()
        
        ultimo_disparo_pc = (i_pc, j_pc)
        
        if res_pc == "T":
            ultimo_resultado_pc = "tocado"
            print("Jaja, voy a por ti")
        elif res_pc == "H":
            ultimo_resultado_pc = "agua" # Reinicia búsqueda tras hundir
            print("¡Vaya, me has hundido el barco! Tendré que buscar en otra zona.")
        else:
            ultimo_resultado_pc = "agua"


if __name__ == "__main__":
    jugar()
