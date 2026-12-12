from collections import Counter
from math import prod
from heapq import nsmallest
from operator import itemgetter

class CounterPlus(Counter):
    def least_common(self, n=None):
        if n is None:
            return sorted(self.items(), key=itemgetter(1), reverse=False)
        return nsmallest(n, self.items(), key=itemgetter(1))
    
def parse(text: str) -> list[int]:
    return CounterPlus([int(n) for n in text.splitlines()])

def multiply(frequencies: list[tuple[int, int]]) -> int:
    return prod([num for num, _ in frequencies])

def part_one(text: str):
    c = parse(text)
    top_three = c.most_common(3)
    return multiply(top_three)

def part_two(text: str):
    c = parse(text)
    bottom_three = c.least_common(3)
    return multiply(bottom_three)

