from aoc.y2015.d06_light_grid import LightGrid

INSTRUCTION_TEMPLATE = r"(turn on|toggle|turn off) (\d{1,3},\d{1,3}) through (\d{1,3},\d{1,3})"

def parse_instruction(line):
    import re

    m = re.match(INSTRUCTION_TEMPLATE, line)
    func = m.group(1)
    start_coords = tuple(map(int, m.group(2).split(',')))
    end_coords = tuple(map(int, m.group(3).split(',')))

    return func, start_coords, end_coords

def execute_instruction(line, grid, part=1):
    func, (start_i, start_j), (end_i, end_j) = parse_instruction(line)

    FUNC_MAP = {
        "turn on": grid.turn_on,
        "toggle": grid.toggle,
        "turn off": grid.turn_off
    }

    BRIGHTNESS_MAP = {
        "turn on": 1,
        "toggle": 2,
        "turn off": -1
    }

    for i in range(start_i, end_i + 1):
        for j in range(start_j, end_j + 1):
            if part == 1:
                FUNC_MAP[func](i, j)
            elif part == 2:
                grid.change_brightness(i, j, BRIGHTNESS_MAP[func])

def count_lights(text: str, part: int) -> int:
    lines = text.splitlines()
    grid = LightGrid()
    for line in lines:
        execute_instruction(line, grid, part)

    return grid.lights_lit

def part_one(text: str) -> int:
    return count_lights(text, 1)

def part_two(text: str) -> int:
    return count_lights(text, 2)
