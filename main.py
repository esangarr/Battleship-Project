import random as rd

"""Objetivos de hoy
    - Archivos

    Completado
    - Y se pueden agregar botes al tablero
    - Filtro de colisiones entre barcos (Si se colocan dos barcos en un mismo lugar)
    - si escribe mal las coordenadas (con un espacio en lugar de coma o letras)
    - si encima los barcos
    - el 10 en el tablero desacomodando la fila
    - Filtro de fomato para coordenadas x,y
    - Comentarios para funciones
    - Funciones para disparar
    - Tabero de referencia
    - Prints cada que haceer algo (mejora experiencia)
    - Ciclo principal (Funcionamiento completo)


    otras cosas
    - Comentarios más especificos

"""

def create_board():
    """Crea y devuelve un tablero de 10x10 inicializado con agua (~).

    Returns:
        Lista de cadenas que representan el encabezado y las 10 filas
        del tablero.
    """
    board = ["   1  2  3  4  5  6  7  8  9  10"]
    for i in range(1,10+1):
        board.append(f"{i} 🌊 🌊 🌊 🌊 🌊 🌊 🌊 🌊 🌊 🌊")
    return board

def loading():
    """Muestra una animación simple de carga en la consola."""
    print("Cargando ҉")
    for l in range(0,2):
        print("*\n~")

def change_board(boat, board, char):
    """Coloca un carácter específico en las coordenadas del tablero.

    Args:
        boat: Lista plana de coordenadas alternadas [fila, columna, ...].
        board: Lista de cadenas que representa el tablero a modificar.
        char: Carácter que se colocará en las posiciones indicadas.
    """
    for j in range(0, len(boat), 2):
        row = boat[j]
        column = boat[j+1]
                
        elementos_fila = board[row].split(" ")
                
        elementos_fila[column] = char
                
        board[row] = " ".join(elementos_fila)

def print_board(board):
    """Imprime el tablero formateado en consola tras una carga breve.

    Args:
        board: Lista de cadenas que representa el tablero a mostrar.
    """
    loading()
    for i in range(0, len(board)):
        if i < 10:
            print(" " + board[i]) # Agrega un espacio visual a las filas 1-9
        else:
            print(board[i])

def valid_direction(boat, direction):
    """Valida si las coordenadas del barco siguen una línea recta.

    Args:
        boat: Lista plana de coordenadas [fila, columna, ...].
        direction: Dirección esperada ('h' horizontal o 'v' vertical).

    Returns:
        True si el barco está alineado en la dirección dada, False en
        caso contrario.
    """
    match direction:
            case "h":
                h_list = []
                for e in range(0, len(boat), 2):
                    h_list.append(boat[e])
    
                right_e = h_list[0]
                for j in h_list:
                    if right_e != j:
                        valid = False
                        break
                    else:
                        valid = True
    
            case "v":
                v_list = []
                for e in range(1, len(boat), 2):
                    v_list.append(boat[e])
        
                right_e = v_list[1]
                for j in v_list:
                    if right_e != j:
                        valid = False
                        break
                    else:
                        valid = True

            case _:
                h_list = []
                for e in range(0, len(boat), 2):
                    h_list.append(boat[e])
                    
                right_e = h_list[0]
                for j in h_list:
                    if right_e != j:
                        valid = False
                        break
                    else:
                        valid = True
                   
    return valid

def valid_continuity(boat, direction):
    """Verifica que las coordenadas del barco sean consecutivas.

    Args:
        boat: Lista plana de coordenadas [fila, columna, ...].
        direction: Dirección del barco ('h' horizontal o 'v' vertical).

    Returns:
        True si las posiciones son continuas sin espacios intermedios,
        False en caso contrario.
    """
    valid = True
    match direction:
        case "h":
            h_list = []
            for e in range(1, len(boat), 2):
                h_list.append(boat[e])

            x = h_list[0]

            for e in h_list:
                if x != e:
                    valid = False
                else:
                    valid = True
                
                x = x + 1 

        case "v":
            v_list = []
            for e in range(0, len(boat), 2):
                v_list.append(boat[e])
            
            x = v_list[0]
            for e in v_list:
                if x != e:
                    valid = False
                else:
                    valid = True
                            
                x = x + 1 

    return valid

def valid_boat(boat):
    """Comprueba que el barco no esté vacío ni exceda el límite de 10.

    Args:
        boat: Lista plana de coordenadas [fila, columna, ...].

    Returns:
        True si todas las coordenadas son menores o iguales a 10, False
        si la lista está vacía o alguna coordenada sale del tablero.
    """

    if boat == []:
        return False

    states = []
    valid = True
    
    for c in boat:
        if c > 10:
            states.append(False)
        else:
            states.append(True)

    if False in states:
        valid = False
    else:
        valid = True


    return valid

def clean_coordinates(i, mode):
    """Solicita y valida un par de coordenadas (x,y) ingresadas.

    Repite la solicitud hasta recibir dos enteros separados por coma
    dentro del rango 1 a 10.

    Args:
        i: Número de punto actual (usado en el modo 'get').
        mode: Modo de captura ('get' para colocar barco, 'shoot' para
            disparar).

    Returns:
        Lista con dos enteros: [x, y] en modo 'get' o [y, x] en modo
        'shoot'.
    """
    while True:
        match mode:
            case "get":
                xy = input(f"\nIngresa tus coordenadas (x,y) en el punto {i}: ")
            case "shoot":
                xy = input(f"\nIngresa tus coordenadas de disparo (x,y): ")

        xy_splited = xy.split(",")

            
        if len(xy_splited) != 2:
            print("\nFormato inválido. Usa el formato x,y (ejemplo: 3,4).")
            continue

        try:
            x = int(xy_splited[0].strip())
            y = int(xy_splited[1].strip())
        except ValueError:
            print("\nSolo se permiten números enteros.")
            continue
                
        if not (1 <= x <= 10 and 1 <= y <= 10):
            print("\nLas coordenadas deben estar entre 1 y 10.")
            continue

        c_int = [x, y] 

        if mode == "shoot":
            c_int = [y, x]
   
        break
    
    return c_int
    
def input_coordinates(boat, size):
    """Solicita al usuario las coordenadas para cada casilla del barco.

    Args:
        boat: Lista donde se agregarán las coordenadas capturadas.
        size: Cantidad de casillas (tamaño) que ocupa el barco.
    """
    print("\nIngresa las coordenadas del tablero donde quieres colocar tu barco. Ingrésalas como x,y (ejemplo: 1,2)")
    
    for i in range(1, size+1):                   
        xy = clean_coordinates(i, "get")
        boat.append(xy[1])
        boat.append(xy[0])

def filter_direction(boat, size, direction):
    """Captura las coordenadas del barco y ajusta su orden según dirección.

    Args:
        boat: Lista donde se almacenarán las coordenadas del barco.
        size: Tamaño del barco en casillas.
        direction: Dirección deseada ('h' horizontal o 'v' vertical).

    Returns:
        Lista con las coordenadas del barco ajustadas a la dirección.
    """
    match direction.lower():
        case "h":
            input_coordinates(boat, size)
            if boat[0] != boat[2]:
                for i in range(0, len(boat), 2):
                    boat[i], boat[i+1] = boat[i+1], boat[i]

        case "v":
            input_coordinates(boat, size)
            if boat[1] != boat[3]:
                for i in range(0, len(boat), 2):
                    boat[i], boat[i+1] = boat[i+1], boat[i]

        case _:
            print("\nNo se seleccionó direccion valida - Usando dirección predeterminada (Horizontal)")
            input_coordinates(boat, size)
            if boat[0] != boat[2]:
                for i in range(0, len(boat), 2):
                    boat[i], boat[i+1] = boat[i+1], boat[i]

    return boat

def get_user_boat(size):
    """Obtiene un barco válido del usuario verificando límites y forma.

    Solicita dirección y coordenadas hasta cumplir con las reglas de
    tablero, alineación y continuidad.

    Args:
        size: Tamaño del barco a crear.

    Returns:
        Lista plana de coordenadas válidas del barco.
    """
    
    direction = input("\n¿En qué dirección irá tu bote, vertical u horizontal? (v-h): ")

    boat = []

    boat = filter_direction(boat, size, direction)

    while valid_boat(boat) == False :
        boat = []
        print("\n--- El barco se sale del tablero. Vuelve a revisar tus coordenadas y coloca otro barco ---")
        boat = filter_direction(boat, size, direction)
        valid_boat(boat)

    while valid_direction(boat, direction) == False:
        boat = []
        print("\n--- El barco no sigue una trayetoria recta. Vuelve a revisar tus coordenadas y coloca otro barco ---")
        boat = filter_direction(boat, size, direction)
        valid_direction(boat, direction)

    while valid_continuity(boat, direction) == False:
        boat = []
        print("\n--- El barco no es continuo. Vuelve a revisar tus coordenadas y coloca otro barco ---")
        boat = filter_direction(boat, size, direction)
        valid_continuity(boat, direction)
        
    return boat

def generate_random_boat(size):
    """Genera un barco con posición y dirección aleatorias.

    Args:
        size: Tamaño del barco en casillas.

    Returns:
        Lista plana de coordenadas generadas aleatoriamente.
    """
    d_int = rd.randint(1,2)
    
    direction = " "
    match d_int:
        case 1:
            direction = "h"
        case 2:
            direction = "v"

    boat = [rd.randint(1,10), rd.randint(1,10)]
    for i in range(1, size):

        match direction:
            case "h":
                boat.append(boat[0])
                boat.append(boat[1]+i)

            case "v":
                boat.append(boat[0]+i)
                boat.append(boat[1])

    return boat

def random_boat_filtered(size):
    """Genera un barco aleatorio garantizando que quede dentro del tablero.

    Args:
        size: Tamaño del barco en casillas.

    Returns:
        Lista plana de coordenadas válidas dentro de los límites.
    """
    
    boat = []

    boat = generate_random_boat(size)
    
    while valid_boat(boat) == False :
        boat = []
        print("El barco generado se sale del tablero...")
        print("Generando nuevo barco")
        boat = generate_random_boat(size)
        valid_boat(boat)

    return boat
 
def avoid_colitions(boat, boats):
    """Detecta si un barco colisiona con alguno ya existente.

    Args:
        boat: Lista plana de coordenadas del barco a verificar.
        boats: Lista de barcos previamente colocados en el tablero.

    Returns:
        True si existe al menos una coordenada superpuesta, False si
        no hay colisiones.
    """
    
    boat_coord = []
    for i in range(0, len(boat), 2):
        boat_coord.append((boat[i], boat[i+1]))

    for b in boats:
        for i in range(0, len(b), 2):
            par_existente = (b[i], b[i+1])
            
            if par_existente in boat_coord:
                return True
                
    return False

def create_bot_boats():
    """Crea y posiciona tres barcos aleatorios sin colisiones para el bot.

    Returns:
        Lista de barcos generados para la computadora.
    """
    boats = []
    size = 2

    print("\n------------ Generaando barcos de la Computadora ------------\n")
    for _ in range(1,3+1):
        loading()
        while True:
            boat = random_boat_filtered(size)
            if avoid_colitions(boat, boats):
                print("Colision de barcos detectada...")
                print("Cambiando la posición del los barcos")
            else:
                break
        
        boats.append(boat)

        size += 1
    print("\n------------ Barcos de la computadora generados ------------\n")
    print(boats)
    return boats

def create_user_board():
    """Crea el tablero del jugador y permite colocar tres barcos.

    Returns:
        Tupla con el tablero del jugador (player_board) y la lista de
        sus barcos (boats).
    """
    player_board = create_board()
    boats = []
    print_board(player_board)
    print(f"\n☸ Coloque sus barcos en el tablero capitán ☸")

    size = 2
    for i in range(1,3+1):
        print(f"\n--------------- Creando barco {i} de tamaño {size}---------------")

        while True:
            boat = get_user_boat(size)
            if avoid_colitions(boat, boats):
                print("¡Error! Ese barco choca con otro. Intenta en otra posición.")
            else:
                break

        change_board(boat, player_board, "⛵")

        boats.append(boat)
        print(f"\n--------------- Barco {i} de tamaño {size} Creado ⛵ ---------------\n")
        print_board(player_board)
        print("\n")
        size += 1

    print(boats)
    return player_board, boats

def shoot(shot ,enemyBoats):
    """Evalúa si un disparo impacta algún barco enemigo.

    Args:
        shot: Lista de dos enteros con las coordenadas del disparo.
        enemyBoats: Lista de barcos enemigos en el tablero.

    Returns:
        True si el disparo coincide con una posición ocupada, False en
        caso contrario.
    """
    hit = False
    for boat in enemyBoats:

        for j in range(0, len(boat)-1, 2):
            xy_actualBoat = [boat[j], boat[j+1]]

            if shot == xy_actualBoat:
                hit = True
                break

        if hit:
            break

    return hit

def user_shoot(referenceBoard, botBoats):
    """Ejecuta el turno de disparo del jugador y actualiza el tablero.

    Marca 'X' en caso de impacto o 'I' en caso de fallo sobre el
    tablero de referencia.

    Args:
        referenceBoard: Tablero donde se registran los disparos del
            jugador.
        botBoats: Lista de barcos de la computadora.
    """
    print("\n---- Tu turno de disparar ---- ")

    shot_coord = clean_coordinates(0, "shoot")

    hit = shoot(shot_coord, botBoats)

    if hit:
        change_board(shot_coord, referenceBoard, "💥")
        print_board(referenceBoard)
        print(f"\n-- Bien hecho, en las coordenadas {shot_coord[1]},{shot_coord[0]} habia un barco --")
    else:
        change_board(shot_coord, referenceBoard, "🚫")
        print_board(referenceBoard)
        print(f"\n-- En las coordenadas {shot_coord[1]},{shot_coord[0]} NO habia un barco --")

def bot_shoot(userBoard, userBoats):
    """Ejecuta un disparo aleatorio de la computadora contra el jugador.

    Marca '💥' si impacta un barco o '🚫' si falla en el tablero del
    usuario.

    Args:
        userBoard: Tablero del jugador donde se marca el disparo.
        userBoats: Lista de barcos del jugador.
    """
    print("\n---- Turno de la Computadora de disparar ---- ")

    shot_coord = [rd.randint(1,10), rd.randint(1,10)]

    hit = shoot(shot_coord, userBoats)

    if hit:
        change_board(shot_coord, userBoard, "💥")
        print_board(userBoard)
        print(f"\n-- La computadora le dio a tu barco en las coordenadas {shot_coord[1]},{shot_coord[0]} --")
    else:
        change_board(shot_coord, userBoard, "🚫")
        print_board(userBoard)
        print(f"\n-- La computadora tiro en {shot_coord[1]},{shot_coord[0]} y fallo el tiro --")
    
def impacts_count(board):
    """Cuenta cuántas casillas con impacto ('💥') hay en el tablero.

    Args:
        board: Lista de cadenas que representa el tablero a revisar.

    Returns:
        Número total de impactos registrados en el tablero.
    """
    impcats = 0
    for row in board[1:]:
        
        impcats = impcats + row.split(" ").count("💥")
    return impcats

def save_history(player_name, result, user_impacts, bot_impacts):
    """Guarda el resultado de la partida en el archivo historial.txt.

    Args:
        player_name: Nombre del jugador.
        result: Texto indicando si ganó o perdió.
        user_impacts: Cantidad de impactos logrados por el jugador.
        bot_impacts: Cantidad de impactos logrados por la computadora.
    """
    with open("historial.txt", "a") as file:
        file.write(f"Jugador: {player_name} | Resultado: {result} | Tus impactos: {user_impacts} | Impactos bot: {bot_impacts}\n")

    print("\nPartida guardada en historial.txt")

def show_history():
    """Muestra en consola las partidas guardadas en history.txt."""
    print("\n--------------- HISTORIAL DE PARTIDAS ---------------")

    try:
        with open("historial.txt", "r") as file:
            content = file.read()
        print(content)

    except FileNotFoundError:
        print("No hay parditas guardadas. ")
    print("--------------- HISTORIAL DE PARTIDAS ---------------\n")

def main(args=0):
    """Inicia la partida de Batalla Naval y coordina los turnos.

    Args:
        args: Argumento opcional sin uso actual (por defecto 0).
    """
    print("\n⋆༺𓆩☠𓆪༻⋆¡Bienvenido a la Batalla Naval!⋆༺𓆩☠𓆪༻⋆\n ")

    player_name = input("Ingresa tu nombre de capitán: ")

    option = input("¿Deseas ver el historial de partidas? (s/n): ").lower()
    if option == "s":
        show_history()

    userBoard, userBoats = create_user_board()
    botBoats = create_bot_boats()
    referenceBoard = create_board()

    print("------------- Tableros generados extitosamente -------------")
    print("-------------------- INICIANDO EL JUEGO --------------------")

    while True:

        if impacts_count(userBoard) == 9:
            print("\n----- La computadora hundió todos tus basrcos. Has perdido la partida -----")
            save_history(player_name, "Derrota", impacts_count(referenceBoard), impacts_count(userBoard))
            break

        if impacts_count(referenceBoard) == 9:
            print("\n----- ¡FELICIDADES LOGRALSTE HUNDIR TODOS LOS BARCOS. HAS GANADO LA PARTIDA -----")
            save_history(player_name, "Victoria", impacts_count(referenceBoard), impacts_count(userBoard))
            break

        user_shoot(referenceBoard, botBoats)
        input("\nPresiona enter para continuar: ")
        bot_shoot(userBoard, userBoats)

    print("Saliendo del juego . . .\n")

if __name__ == "__main__":
    main()