from dataclasses import dataclass

import y2026.shared as shared

## Data
raw = shared.read_file("day02.txt")
# test = shared.read_file("day02-test.txt")


## Functions
def forward_distance(start: str, stop: str) -> int:
    waypoints = "roygbvroygb"
    i = waypoints.index(start)
    j = waypoints[i:].index(stop)
    return j - i


def solve(test):
    distance = 0
    position = test[0]
    for x in test[1:]:
        distance += forward_distance(position, x)
        position = x
    return distance


def solve2(test):
    pass


## Testing
assert solve("roygbv") == 11
assert solve2(test) == None


## Solutions
print(f"Solution to part 1: {solve(raw)}")
print(f"Solution to part 2: {solve2(raw)}")
