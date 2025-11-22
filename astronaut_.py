"""
This program creates a visual language that brings an astronaut game station to life. It implements an algorithm that computes the possible moves from the astronaut’s current position (only up, down, left and right) and locates the escape pod to guide the astronaut through the corridor, step by step, until he reaches the escape pod and successfully evacuates the Vega Outpost. The astronaut cannot go across hull bridges or outside the grid. The astronaut can also only moves through the corridoe but not  otherwise.

👨 - Astronaut, 🚧 - hull bridge, 🟢 - corridor, 🛸 - Escape pod 
"""
import random

def generate_station():
    """
    generates a 2D station map of the game and always ensures that there is a way to the escape pod from the astronaut
    """
    station_map = []
    rows = random.randint(6,8)
    columns = random.randint(6,8)

    for row in range(rows):
        station_map.append(['*'] * columns)

    astronaut_x = random.randint(0, rows-1)
    astronaut_y = random.randint(0, columns-1)
    station_map[astronaut_x][astronaut_y] = 'A'

    escape_pod_x, escape_pod_y = astronaut_x, astronaut_y
    while escape_pod_x == astronaut_x and escape_pod_y == astronaut_y:
        escape_pod_x = random.randint(0, rows-1)
        escape_pod_y = random.randint(0, columns-1)
    station_map[escape_pod_x][escape_pod_y] = 'E'

    x, y = astronaut_x, astronaut_y
    path_coords = [(x,y)]

    while x != escape_pod_x:
        if x < escape_pod_x:
            x += 1
        else:
            x -= 1
        if station_map[x][y] != 'E':
            station_map[x][y] = '*'
        path_coords.append((x,y))

    while y != escape_pod_y:
        if y < escape_pod_y:
            y += 1
        else:
            y -= 1
        if station_map[x][y] != 'E':
            station_map[x][y] = '*'
        path_coords.append((x,y))

    for r in range(rows):
        for c in range(columns):
            if (r,c) not in path_coords and station_map[r][c] not in ('A','E'):
                station_map[r][c] = random.choice(['*','#'])

    return station_map
    
def get_emoji(char):             
    """
    uses the nested data structure to retrieve and return the corresponding emoji 
    """
    emoji_list = [['A','👨'],
             ['#','🚧'],
             ['*','🟢'],
             ['E','🛸']]
    for each_list in emoji_list:
        symbol = each_list[0]
        emoji = each_list[1]
        if char == symbol:
            return emoji

def display_station(station_map):
    """
    displays each character ('A','*','#','E') in the station_map 2D list with its corresponding emoji
    """
    for row in station_map:
        for char in row:                         
            print(get_emoji(char), end = " ")    
        print()
    
def find_astronaut(station_map):
    """
    returns the coordinates of the astronaut’s position as a tuple 
    """
    row = len(station_map)
    col = len(station_map[0])
    for row_element in range(row):
        for col_element in  range(col):
            if station_map[row_element][col_element] == "A":     
                row_index = row_element      
                col_index = col_element
                return (row_index,col_index)
                
def locate_escape_pod(station_map):
    """
    if 'E' exists in the grid, the function returns the coordinates of the escape pod position as a tuple (row_index, col_index), otherwise the function returns None.

    """
    for every_row in station_map:
        row = len(station_map)
        col = len(station_map[0])
        for row_element in range(row):
            for col_element in  range(col):
                if station_map[row_element][col_element] == "E":   
                    row_index = row_element
                    col_index = col_element
                    return (row_index,col_index) 
    return None
                
def get_valid_moves(station_map,pos):
    """
    finds and returns a list of tuples called valid_moves that represents all valid moves from pos - the astronaut’s current position.

    """
    rows = len(station_map)
    cols = len(station_map[0])
    valid_moves = []
    if pos!= None:
        row = pos[0]
        col = pos[1]
  
        if row-1 >= 0:
            if station_map[row -1][col] in ('*','E'):  
                valid_moves.append((row -1, col))
            
        if row+1 < rows:
            if station_map[row +1][col] in ('*','E'):
                valid_moves.append((row +1, col))
            
        if col-1 >= 0:
            if station_map[row][col -1] in ('*','E'):
                valid_moves.append((row, col-1))
                    
        if col+1 < cols:
            if station_map[row][col+1] in ('*','E'):
                valid_moves.append((row, col+1))
            
    return valid_moves

def get_move(valid_moves, pos):
    """
    converts the valid string direction into a new position converted_move, based on the astronaut’s current position, returns the converted_move only if it is in the valid_moves list

    """
    POSSIBLE_MOVES = ['up','down','right','left'] 
    user_input = input('\nEnter move: ')
    final_input = user_input.lower().strip() 
    row,col = pos      
    while final_input not in POSSIBLE_MOVES:
        print('Invalid input: Enter a valid move (up, down, right, left)')
        user_input = input('\nEnter move: ')
        final_input = user_input.lower().strip()   
    
    #assigns the new converted values based on the user input 
    if final_input == 'left':
        converted_move = ((row,col-1))
    elif final_input == 'right':
        converted_move = ((row,col+1))
    elif final_input == 'up':
        converted_move = ((row-1,col))
    elif final_input == 'down':
        converted_move = ((row+1,col))
    
    #loops to ask the question untill the converted move is in the valid_moves list
    while converted_move not in valid_moves:    #asks the user to re enter an input till it is in valid_moves
        new_input = input('\nEnter move: ')
        print('Invalid input: Enter a valid move (up, down, right, left)')
        final_input = new_input.lower().strip()
        while final_input not in POSSIBLE_MOVES:
            new_input = input('\nEnter move: ')
            print('Invalid input: Enter a valid move (up, down, right, left)')
            final_input = new_input.lower().strip()  
            
        if final_input == 'left':
            converted_move = ((row,col-1))
        elif final_input == 'right':
            converted_move = ((row,col+1))
        elif final_input == 'up':   
            converted_move = ((row-1,col))
        elif final_input == 'down':
            converted_move = ((row+1,col)) 
    return converted_move  
            
def move_astronaut(station_map, pos, converted_move):
    """
    updated the astronaut's position in the station map, based on the converted_move
    """
    row,col = pos    
    converted_row,converted_col = converted_move
    # updates the locations of the corridor and the astronaut 
    station_map[row][col] = '*'
    station_map[converted_row][converted_col] = 'A'        
    
def main():
    """
    accumulates all the udf's according to the lab's requirements
    """
    station_map = generate_station()
    display_station(station_map)
    pos = find_astronaut(station_map)
    esc_location = locate_escape_pod(station_map)
    if esc_location == None:       #if there's no escape pod on the grid
        print("Critical: station-map shows zero escape pods. Good luck!")
        return   
    else: 
        while pos != esc_location:
            valid_moves = get_valid_moves(station_map,pos)
            converted_move = get_move(valid_moves, pos)
            move_astronaut(station_map, pos, converted_move)
            display_station(station_map)
            pos = find_astronaut(station_map)
          
        print('You have reached the escape pod!')
    
main()