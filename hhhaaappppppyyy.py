#CCCLLLAAASSSSSS
from hhhhhhaaaaappppppppppyyyyy import *
import random

addyson = '🧸 '  
explosion = '🤯 '
miss = '😫 '



class ShipSegment:
    def __init__(self, is_enemy):
        self.hit = False
        self.is_enemy = is_enemy
    def __str__(self):
        if self.hit:
            return explosion
        elif self.is_enemy:
            return "   "
        else:
            return addyson

class Ship:
    def __init__(self, name, size, row, col, is_enemy):
        self.name = name
        self.size = size
        self.segments = [ShipSegment(is_enemy) for i in range(size)]
        self.orgin_row = row
        self.orgin_col = col

    def is_sunk(self):
        for seg in self.segments:
            if not seg.hit:
                return False
        return True

    def get_segment(self, row, col):
        return self.segments[max(abs(self.orgin_row-row,),abs (self.orgin_col-col))]
    def fire(self, row, col):
        seg = self.get_segment(row, col)
        seg.hit = True

        if self. is_sunk():
            return f"YOU SUNK THE {self.name} OPPONENTS SHIP!"
        else:
            return 'YOU HIT YOUR OPPONENTS SHIP!'

class Grid:
    def __init__(self, rows, cols):
        self.cols = cols
        self.rows = rows
        self.grid = [['   ' for i in range (cols)]for i in range (rows)]

    def __str__(self):

        grid_str = 3*' '

        for c in range(self.cols):
            grid_str += 3*' ' +str(c)

        grid_str += '\n'

        grid_str += 4*' ' + '┏'

        for i in range(self.cols -1):
            grid_str += '━━━┳'

        grid_str += '━━━┓ \n'

        row_lables = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        for r in range (self.rows):
            grid_str += f'  {row_lables[r]} ┃'

            for c in range(self.cols):
                if isinstance(self.grid[r][c], Ship):
                    seg = self.grid[r][c].get_segment(r,c)
                    grid_str += f'{seg}┃'
                else:
                    grid_str += f'{self.grid[r][c]}┃'

            grid_str += '\n'

            if r != self.rows -1:
                grid_str += 4*" "  +  "┣"

                for i in range (self.cols - 1):
                    grid_str += '━━━╋'

                grid_str += '━━━┫ \n'


        grid_str += 4*' ' + '┗'

        for i in range(self.cols - 1):
            grid_str += '━━━┻'

        grid_str += '━━━┛ \n'

        return grid_str

    def place_ship(self, name, size, dir, row, col, is_enemy):

        if col + size * dir[0] > self.cols or row + size * dir[1] > self.rows:
            return False  

        for i in range (dir[0] * size):
            if isinstance(self.grid[row][col + i], Ship):
                return False 
        for i in range (dir[1] * size):
            if isinstance(self.grid[row + i][col], Ship):
                return False 

        addy = Ship(name, size, row, col, is_enemy)

        for i in range (dir[0] * size):
            self.grid[row][col +i] = addy
        for i in range (dir[1] * size):
            self.grid[row +i][col] = addy

        return True

    def fire(self, row, col): 
        if isinstance(self.grid[row][col], Ship):
            return self.grid[row][col].fire(row,col)
        else:
            self.grid[row][col] = miss
            return "Missed."

    def is_game_over(self):
        for row in self.grid:
            for cell in row:
                if isinstance(cell, Ship) and not cell.is_sunk():
                    return False
        return True 
    
class Player:
    def __init__(self, name, grid_rows, grid_cols):
        self.name = name
        self.grid = Grid(grid_rows, grid_cols)

    def place_ships(self):
        print("If your happy and you know it place a ship. If your happy and you know it place a ship. If your happy and you know it and you really want to show it. If your happy and you know it place a ship.  ")
        input('Press ENTER to begin...')

        ships = {'X-large' : 5,
                 'large' : 4,
                 'medium' : 3,
                 'medium 2' : 3,
                 'small' : 2
                 }

        for ship in ships:
            reset_screen()
            print(f"Now you are placing {ship} that is {ships[ship]} long:\n")
            print(self.grid)
            separator()

            valid = False
            while not valid:
                row = input('Please select a row for your ship!')
                col = input('Please select a col for your ship!')
                direction = input("Would you like your ship to be horizontal or verdicle? (H\V): ")

                row = row_to_int(row, self.grid.rows)
                col = col_to_int(col, self.grid.cols)
                direction = dir_to_tuple(direction)

                if not(None in (row, col, direction)):
                    valid = self.grid.place_ship(ship, ships[ship], direction, row, col, is_enemy = False)

                if not valid:
                    print(coloured_str(' You may not put your ship here. Please try gain. Emergency code red '))
    def take_turn(self, enemy_grid):
        reset_screen()
        print(f" It's your turn. Get ready: \n")
        print(enemy_grid)
        print()
        print(self.grid)
        separator()

        valid = False

        while not valid:
            print(" FIRE IN THE HOLE!!! Oops, were would you like to fire? ")
            row = input("Row: ")
            col = input("Column: ")

            row = row_to_int(row, self.grid.rows) 
            col = col_to_int(col, self.grid.cols) 

            if not(None in (row, col)):
                valid = True
                fire_msg = enemy_grid.fire(row, col)
                reset_screen()
                print(enemy_grid)
                print(self.grid)
                separator()
                print(fire_msg)
                input(" Feel free to get out of here or if you want to play again press ENTER and scream! ")
            else:
                print(coloured_str(" You missed. Plese try again on your next turn. ")) 
    def is_defeat(self):
        return self.grid.is_game_over()

class ComputerPlayer:
    def __init__(self, grid_rows, grid_cols):
        self.grid = Grid(grid_rows, grid_cols)
        self.shots = []

    def place_ships(self):
        ships = {'X-large' : 5,
                 'large' : 4,
                 'medium' : 3,
                 'medium 2' : 3,
                 'small' : 2
                 }

        for ship in ships:

            valid = False
            while not valid:
                row = random.randint(0, self.grid.rows - 1)
                col = random.randint(0, self.grid.cols - 1)
                direction = (1,0) if random.randint(0,1) == 1 else (0,1)

                valid = self.grid.place_ship(ship, ships[ship], direction, row, col, is_enemy = True)

    def take_turn(self, enemy_grid):
        reset_screen()
        print(" Computer's turn: \n")
        print(enemy_grid)
        print()
        print(self.grid)
        separator()

        valid = False

        while not valid:
            row = random.randint(0, self.grid.rows - 1)
            col = random.randint(0, self.grid.cols - 1)

            if not (row, col) in self.shots:
                valid = True
                row_lables = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
                fire_msg = enemy_grid.fire(row, col)

                print(enemy_grid)
                separator()
                print(f'The computer fired at ({row_lables[row]}, {col}).')
                print(fire_msg)
                self.shots.append((row,col))
                input(" Feel free to get out of here or if you want to play again press ENTER and scream! ")
           
    def is_defeat(self):
        return self.grid.is_game_over()
