# --- Day 1: No Time for a Taxicab ---
import copy
from typing import Tuple, Dict, List, Any

# First, get the number of blocks away from starting point
# Initiate starting state
STARTING_STATE = {
    "facing": "N",
    "coords": [0, 0]
}

def move(state: Dict[str, str or List[int]], direction: str, moves: int) -> Dict[str, Any]:
    '''
    Takes coords, direction and number of moves and returns
    new coordinates.
    '''
    facing = state["facing"]
    coords = state["coords"]

    if direction == "L":
        if facing == "N":
            coords[0] -= moves
            facing = "W"
        elif facing == "S":
            coords[0] += moves
            facing = "E"
        elif facing == "E":
            coords[1] += moves
            facing = "N"
        elif facing == "W":
            coords[1] -= moves
            facing = "S"
    
    elif direction == "R":
        if facing == "N":
            coords[0] += moves
            facing = "E"
        elif facing == "S":
            coords[0] -= moves
            facing = "W"
        elif facing == "E":
            coords[1] -= moves
            facing = "S"
        elif facing == "W":
            coords[1] += moves
            facing = "N"

    return {"facing": facing, "coords": coords}

def split_instruction(instruction: str) -> Tuple[str, int]:
    '''
    Splits instruction from list into
    a direction and number of moves.
    '''
    direction = instruction[0]
    moves = int(instruction[1:])

    return direction, moves

def get_destination(starting_state: Dict[str, str or List[int]], instructions: List[str]) -> Tuple[int, int]:
    '''
    Iterate through instruction list and get the final destination coordinates.
    '''
    current_state = starting_state

    for step in instructions:
        direction, moves = split_instruction(step)
        current_state = move(current_state, direction, moves)

    return current_state["coords"]

def get_manhattan_distance(destination_coords: Tuple[int, int], starting_coords: Tuple[int, int] = (0, 0)) -> int:
    '''Calculate manhattan distance between destination and start'''
    from scipy.spatial.distance import cityblock
    return cityblock(destination_coords, starting_coords)

def create_path(data):

    path = []
    current_state = copy.deepcopy(STARTING_STATE)

    for arc in data:
        direction, moves = split_instruction(arc)
        current_coords = current_state["coords"].copy()
        current_state = move(current_state, direction, moves)
        ending_coords = current_state["coords"].copy()
        x1, y1 = current_coords
        x2, y2 = ending_coords
        step = 1 if y1 < y2 or x1 < x2 else -1
        if x1 == x2:
            path.extend([(x1, y) for y in range(y1, y2, step)])
        elif y1 == y2:
            path.extend([(x, y1) for x in range(x1, x2, step)])

    return path

def find_first_duplicate(path):
    visited = []

    while path:
        current = path.pop(0)
        if current in visited:
            return current
        visited.append(current)

def part_one(text: str) -> int:
    data = text.split(', ')
    start = copy.deepcopy(STARTING_STATE)
    return get_manhattan_distance(get_destination(start, data))

def part_two(text: str) -> int:
    data = text.split(', ')
    return get_manhattan_distance(find_first_duplicate(create_path(data)))
