#MAIN
from hhhhhhaaaaappppppppppyyyyy import reset_screen
from hhhaaappppppyyy import *

print(" Hello! Welcome to the game of battle ship!")
name = input(" What would you like to name yourself in this game of battleship?")

name2 = Player(name, 10, 10)
enemy = ComputerPlayer(10, 10)

turn = 1

name2.place_ships()
enemy.place_ships()

while not (name2.is_defeat() or enemy.is_defeat()):
    if turn == 1:
        name2.take_turn(enemy.grid)

        turn = 2
    else:
        enemy.take_turn(name2.grid)

        turn = 1
reset_screen()

if name2.is_defeat():
    print(' The computer won. Too bad. Do you want to play again?:(')  
else:
    print(f' You won {name2. name}! Rematch?!?')                                                                                                    