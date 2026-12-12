def surface_area(l, w, h) -> int:
    return 2*l*w + 2*w*h + 2*h*l

def smallest_side(l, w, h) -> int:
    return min(l*w, w*h, l*h)

def required_paper(l, w, h) -> int:
    return surface_area(l, w, h) + smallest_side(l, w, h)

def smallest_perimeter(l, w, h) -> int:
    return min(2*l + 2*w, 2*w + 2*h, 2*l + 2*h)

def bow_length(l, w, h) -> int:
    return l*w*h

def required_ribbon(l, w, h) -> int:
    return smallest_perimeter(l, w, h) + bow_length(l, w, h)

def parse(text: str) -> list[tuple[int, ...]]:
    return [tuple(map(int, line.split('x'))) for line in text.splitlines()]

def part_one(text: str) -> int:
    return sum([required_paper(*d) for d in parse(text)])

def part_two(text: str) -> int:
    return sum([required_ribbon(*d) for d in parse(text)])
