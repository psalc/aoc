from typing import List, Tuple

number_pad = {
    (0, 2): 1,
    (1, 2): 2,
    (2, 2): 3,
    (0, 1): 4,
    (1, 1): 5,
    (2, 1): 6,
    (0, 0): 7,
    (1, 0): 8,
    (2, 0): 9
}

def parse_line(line: List[str], starting_position: Tuple[int, int]) -> Tuple[Tuple[int, int], int]:
    x, y = starting_position

    for step in line:
        if step == 'L' and x > 0:
            x -= 1
        if step == 'U' and y < 2:
            y += 1
        if step == 'R' and x < 2:
            x += 1
        if step == 'D' and y > 0:
            y -= 1
    
    return (x, y), number_pad[(x, y)]

letter_pad = {
    (2, 0): 'D',
    (1, 1): 'A',
    (2, 1): 'B',
    (3, 1): 'C',
    (0, 2): '5',
    (1, 2): '6',
    (2, 2): '7', 
    (3, 2): '8',
    (4, 2): '9',
    (1, 3): '2',
    (2, 3): '3',
    (3, 3): '4',
    (2, 4): '1'
}

def parse_letter_line(line: List[str], starting_pos: Tuple[int, int]) -> Tuple[Tuple[int, int], str]:
    x, y = starting_pos
    valid_pos = letter_pad.keys()

    for step in line:
        if step == 'L' and (x-1, y) in valid_pos:
            x -= 1
        if step == 'R' and (x+1, y) in valid_pos:
            x += 1
        if step == 'U' and (x, y+1) in valid_pos:
            y += 1
        if step == 'D' and (x, y-1) in valid_pos:
            y -= 1

    return (x, y), letter_pad[(x, y)]

def parse(text: str) -> List[List[str]]:
    return [list(line.strip()) for line in text.splitlines()]

def part_one(text: str) -> list:
    code = []
    starting_position = (1, 1)
    for line in parse(text):
        starting_position, digit = parse_line(line, starting_position)
        code.append(digit)
    return code

def part_two(text: str) -> list:
    code = []
    starting_pos = (0, 2)
    for line in parse(text):
        starting_pos, digit = parse_letter_line(line, starting_pos)
        code.append(digit)
    return code
