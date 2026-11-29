import random as rd

"""Objetivos de hoy
    - Funciones para disparar
    - Tabero de referencia
    - Ciclo principal
    - Funcionamiento completo
    - Archivos

    Completado
    - Y se pueden agregar botes al tablero
    - Filtro de colisiones entre barcos (Si se colocan dos barcos en un mismo lugar)
    - si escribe mal las coordenadas (con un espacio en lugar de coma o letras)
    - si encima los barcos
    - el 10 en el tablero desacomodando la fila
    - Filtro de fomato para coordenadas x,y

    
    Faltante


    otras cosas
    - Comentarios para funciones
    - Prints cada que haceer algo (mejora experiencia)
    - Comentarios en las fucnines describiendo su funcion
    - Comentarios más especificos

"""

def create_board():
    board = ["  1 2 3 4 5 6 7 8 9 10"]
    for i in range(1,10+1):
        board.append(f"{i} ~ ~ ~ ~ ~ ~ ~ ~ ~ ~")
    return board

def loading():
    print("Cargando ҉")
    for l in range(0,2):
        print("*\n~")

def change_board(boat, board, char):
    for j in range(0, len(boat), 2):
        row = boat[j]
        column = boat[j+1]
                
        elementos_fila = board[row].split(" ")
                
        elementos_fila[column] = char
                
        board[row] = " ".join(elementos_fila)

def print_board(board):
    loading()
    for i in range(0, len(board)):
        if i < 10:
            print(" " + board[i]) # Agrega un espacio visual a las filas 1-9
        else:
            print(board[i])

def valid_direction(boat, direction):
    match direction:
            case "h":
                h_list = []
                for e in range(0, len(boat), 2):
                    h_list.append(boat[e])
    
                right_e = h_list[0]
                for j in h_list:
                    if right_e != j:
                        valid = False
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
                    else:
                        valid = True
                   
    return valid

def valid_continuity(boat, direction):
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
    while True:
        match mode:
            case "get":
                xy = input(f"Tus coordenadas (x,y) en el punto {i}: ")
            case "shoot":
                xy = input(f"Ingresa tus coordenadas de disparo (x,y): ")

        xy_splited = xy.split(",")
            
        if len(xy_splited) != 2:
            print("Formato inválido. Usa el formato x,y (ejemplo: 3,4).")
            continue
                
        try:
            x = int(xy_splited[0].strip())
            y = int(xy_splited[1].strip())
        except ValueError:
            print("Solo se permiten números enteros.")
            continue
                
        if not (1 <= x <= 10 and 1 <= y <= 10):
            print("Las coordenadas deben estar entre 1 y 10.")
            continue

        c_int = [x, y] 

        if mode == "shoot":
            c_int = [y, x]
   
        break
    
    return c_int
    
def input_coordinates(boat, size):
    print("\nIngresa las coordenadas del tablero donde quieres colocar tu barco. Ingrésalas como x,y (ejemplo: 1,2)")
    
    for i in range(1, size+1):                   
        xy = clean_coordinates(i, "get")
        boat.append(xy[1])
        boat.append(xy[0])

def filter_direction(boat, size, direction):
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
            print("No se selecciono direccion valida - Usando dirección predeterminada (Horizontal)")
            input_coordinates(boat, size)
            if boat[0] != boat[2]:
                for i in range(0, len(boat), 2):
                    boat[i], boat[i+1] = boat[i+1], boat[i]

    return boat

def get_user_boat(size):
    
    direction = input("\n¿En qué dirección irá tu bote, vertical u horizontal? (v-h): ")

    boat = []

    boat = filter_direction(boat, size, direction)

    while valid_boat(boat) == False :
        boat = []
        print("El barco se sale del tablero. Vuelve a revisar tus coordenadas y coloca otro barco.")
        boat = filter_direction(boat, size, direction)
        valid_boat(boat)

    while valid_direction(boat, direction) == False:
        boat = []
        print("El barco no sigue una trayetoria recta. Vuelve a revisar tus coordenadas y coloca otro barco.")
        boat = filter_direction(boat, size, direction)
        valid_direction(boat, direction)

    while valid_continuity(boat, direction) == False:
        boat = []
        print("El barco no es continuo. Vuelve a revisar tus coordenadas y coloca otro barco.")
        boat = filter_direction(boat, size, direction)
        valid_continuity(boat, direction)
        
    return boat

def generate_random_boat(size):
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
    bot_board = create_board()
    boats = []

    print_board(bot_board)

    size = 2
    for _ in range(1,3+1):

        while True:
            boat = random_boat_filtered(size)
            print(boat)
            if avoid_colitions(boat, boats):
                print("¡Error! Ese barco choca con otro. Intenta en otra posición.")
            else:
                break

        #Comentar esto despues
        change_board(boat, bot_board, "B")

        boats.append(boat)
        print_board(bot_board)

        size += 1

    print(boats)
    return boats

def create_user_board():
    player_board = create_board()
    boats = []
    print_board(player_board)
    print(f"\nColoca tus barcos en el tablero ☸")

    size = 2
    for i in range(1,3+1):
        print(f"\n--------------- Creando barco {i} ---------------")

        while True:
            boat = get_user_boat(size)
            if avoid_colitions(boat, boats):
                print("¡Error! Ese barco choca con otro. Intenta en otra posición.")
            else:
                break

        change_board(boat, player_board, "B")

        boats.append(boat)
        print(f"\n--------------- Barco {i} Creado  𓊝  Tamaño: {size}---------------")
        print_board(player_board)
        print("\n")
        size += 1

    print(boats)
    return player_board, boats

def shoot(shot ,enemyBoats):
    hit = False
    for boat in enemyBoats:

        for j in range(0, len(boat)-1, 2):
            xy_actualBoat = [boat[j], boat[j+1]]
            print("Buscando barcos en el tablero ...")

            if shot == xy_actualBoat:
                hit = True
                break

        if hit:
            break

    return hit

def user_shoot(referenceBoard, botBoats):
    print("\n---- Tu turno de disparar ---- ")

    shot_coord = clean_coordinates(0, "shoot")

    hit = shoot(shot_coord, botBoats)

    if hit:
        change_board(shot_coord, referenceBoard, "X")
        print_board(referenceBoard)
        print(f"Felicidades en las coordenadas {shot_coord[0]},{shot_coord[1]} habia un barco")
    else:
        change_board(shot_coord, referenceBoard, "I")
        print_board(referenceBoard)
        print(f"En las coordenadas {shot_coord[0]},{shot_coord[1]} NO habia un barco")

def bot_shoot(userBoard, userBoats):
    print("\n---- Turno de la Computadora de disparar ---- ")

    shot_coord = [rd.randint(1,10), rd.randint(1,10)]

    hit = shoot(shot_coord, userBoats)

    if hit:
        change_board(shot_coord, userBoard, "X")
        print_board(userBoard)
        print(f"La computadora le dio a tu barco en las coordenadas {shot_coord[0]},{shot_coord[1]}")
    else:
        change_board(shot_coord, userBoard, "I")
        print_board(userBoard)
        print(f"La computadora fallo este tiro.")


    
def main(args=0):
    print(f"⋆༺𓆩☠︎︎𓆪༻⋆¡Bienvenido a la Batalla Naval!⋆༺𓆩☠︎︎𓆪༻⋆\n ")
    userBoard, userBoats = create_user_board()
    botBoats = create_bot_boats()
    user_shoot(create_board(),botBoats)
    bot_shoot(userBoard, userBoats)

if __name__ == "__main__":
    main()