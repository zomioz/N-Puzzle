import sys
from my_class import Data


def checker_and_open() -> bool | object:

    if len(sys.argv) != 2:
        print("Error: Need a file as Input")
        return False

    try :
            file = open(sys.argv[1])
            return file

    except (FileNotFoundError, PermissionError, IsADirectoryError) as error:
        print(error)
        return False


def parser_file(file: object) -> list | bool:

    lst = list()
    first_line = True
    
    for line in file:
        line = line.strip()

        if first_line:
            if "# This puzzle is unsolvable" in line:
                print("Error: This puzzle is unsolvable")
                return False
            elif "# This puzzle is solvable" not in line:
                print("Error: First line must contain solvability comment")
                return False
            first_line = False
            continue
        
        if (x := line.find('#')) != -1:
            line = line[:x]
        lst.append(line)
    return lst


def create_data_class(lst: list):
    """Parse input and return (state_tuple, size)"""
    size = None
    state_list = []
    
    for x in lst:
        if not x:
            continue
        parts = x.split()
        if len(parts) == 1:
            size = int(parts[0])
        else:
            state_list.append(tuple(int(num) for num in parts))
    
    return (tuple(state_list), size)