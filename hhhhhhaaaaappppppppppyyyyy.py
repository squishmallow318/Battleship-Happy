#UUUUUTTTTTIIIIILLLLLSSSSS
ESC = '\033['

def coloured_str(string, col = 'red'):
    cols = {
        'red' : 31,
        'green' : 32,
        'yellow' : 33
    }

    return f'{ESC} {cols[col]}m{string}{ESC}m'
def reset_screen():
    print (f'{ESC}2J{ESC}H')
    print('\n\n')
def separator():
    print()
    print(32*'-')
    print()
def row_to_int(row, num_rows):
    row_lables = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'[:num_rows]

    row = row.upper().strip()

    if not row in row_lables:
        return None
    else:
        return row_lables.index(row)

def col_to_int(col, num_col):
    nums = '0123456789'
    col = col.strip()

    if len(col) < 1:
        return None

    for char in col:
        if not char in nums:
            return None
    else:
        col = int(col)
        if col < 0 or col >= num_col:
            return None
        else:
            return col
def dir_to_tuple(dir):
    dir = dir.upper().strip()

    if dir == 'H':
        return(1,0)

    elif dir == 'V':
        return(0,1)
    else:
        return None