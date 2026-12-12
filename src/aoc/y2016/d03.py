from typing import Tuple, List

def test_triangle(triangle: Tuple[int, int, int]) -> bool:
    a, b, c = triangle
    sides = [a, b, c]
    greatest = sides.pop(sides.index(max(sides)))
    if sum(sides) > greatest:
        return True
    return False

def count_triangles(triangles: List[Tuple[int, int, int]]) -> int:
    test_results = [test_triangle(triangle) for triangle in triangles]
    return sum(test_results)

def reorganize_triangles(raw_data: List[List[str]]) -> List[List[str]]:
    triangles = []
    for a, b, c in grouper(raw_data, 3):
        triangles.extend(list(zip(a, b, c)))
    return triangles

# Recipe from itertools
def grouper(iterable, n, *, incomplete='fill', fillvalue=None):
    from itertools import zip_longest
    "Collect data into non-overlapping fixed-length chunks or blocks"
    # grouper('ABCDEFG', 3, fillvalue='x') --> ABC DEF Gxx
    # grouper('ABCDEFG', 3, incomplete='strict') --> ABC DEF ValueError
    # grouper('ABCDEFG', 3, incomplete='ignore') --> ABC DEF
    args = [iter(iterable)] * n
    if incomplete == 'fill':
        return zip_longest(*args, fillvalue=fillvalue)
    if incomplete == 'strict':
        return zip(*args, strict=True)
    if incomplete == 'ignore':
        return zip(*args)
    else:
        raise ValueError('Expected fill, strict, or ignore')

def parse(text: str) -> List[Tuple[int, ...]]:
    return [tuple(map(int, line.strip().split())) for line in text.splitlines()]

def part_one(text: str) -> int:
    return count_triangles(parse(text))

def part_two(text: str) -> int:
    return count_triangles(reorganize_triangles(parse(text)))
