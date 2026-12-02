from dataclasses import dataclass

import y2026.shared as shared

## Data
raw = shared.read_file("day02.txt")[0]
# test = shared.read_file("day02-test.txt")


## Functions
def forward_distance(start: str, stop: str) -> int:
    waypoints = "roygbvroygbv"
    i = waypoints.index(start)
    j = waypoints[i + 1 :].index(stop)
    return j + 1


def rearrange(program: str) -> str:
    sort_order = list("rvbgyo")
    program_list = list(program)
    program_list.sort(key=lambda x: sort_order.index(x))
    return "".join(program_list)


def solve(test):
    distance = 0
    position = "r"
    for x in test:
        distance += forward_distance(position, x)
        position = x
    return distance


def solve2(test):
    test = rearrange(test)
    return solve(test)


## Testing
assert solve("obbvb") == 16
assert solve("roygbv") == 11
assert solve("vbgyor") == 30
assert solve("vvvvvv") == 35
assert rearrange("rybryb") == "rrbbyy"
assert solve2("rybryb") == 32
assert solve2("vrvbvg") == 33
assert solve2("groovyyoyo") == 55
assert solve2("roygbvroygbvroygbv") == 103


## Solutions
print(f"Solution to part 1: {solve(raw)}")
print(f"Solution to part 2: {solve2(raw)}")
