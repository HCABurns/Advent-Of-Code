import API
from collections import Counter

example = API.get_example()
inputs = API.get_input()

def parse(inputs):
    return inputs[0]

def part1(inputs):

    program = parse(inputs)
    pattern = "roygbv"
    pointer = 0
    pattern_pointer = 0
    dist = 0
    total_dist = 0
    while pointer < len(program):
        if program[pointer] == pattern[pattern_pointer] and dist != 0:
            total_dist += dist
            dist = 0
            pointer += 1
        pattern_pointer = (pattern_pointer+1)%len(pattern)
        dist += 1
    return total_dist


def part2(inputs):

    program = parse(inputs)
    pattern = "roygbv"

    count = Counter(program)
    total = 0
    new_program = []
    for char in pattern[0]+pattern[1:][::-1]:
        new_program.append(char*count[char])
    program = "".join(new_program)
    
    pointer = 0
    pattern_pointer = 0

    dist = 0
    total_dist = 0
    while pointer < len(program):
        if program[pointer] != pattern[pattern_pointer] or dist == 0:
            dist += 1
            pattern_pointer = (pattern_pointer+1)%len(pattern)
        else:
            total_dist += dist
            dist = 1
            pattern_pointer = (pattern_pointer+1)%len(pattern)
            pointer += 1
    return total_dist


print(part1(example))
print(part1(inputs))
print(part2(example))
print(part2(inputs))
