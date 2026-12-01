import API
import math
from time import time
from collections import Counter
import heapq

example = API.get_example()
inputs = API.get_input()

def parse(inputs):
    inputs = [int(i) for i in inputs]

    return inputs

def part1(inputs):
    counts = Counter(parse(inputs))
    top3 = heapq.nlargest(3, counts, key=counts.get)
    return math.prod(top3)

def part2(inputs):
    counts = Counter(parse(inputs))
    bottom3 = heapq.nsmallest(3, counts, key=counts.get)
    return math.prod(bottom3)

t1 = time()
print(part1(example))
print(part1(inputs))
print(f"Part 1: {round((time()-t1)*1000)}ms\n")
t1 = time()
print(part2(example))
print(part2(inputs))
print(f"Part 2: {round((time()-t1)*1000)}ms")


