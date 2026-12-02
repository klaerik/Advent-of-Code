from dataclasses import dataclass, field

import y2026.shared as shared

## Data
raw = shared.read_file("day01.txt")
test = shared.read_file("day01-test.txt")

## Functions
@dataclass
class Counter:
    data: list | tuple
    counts: dict = field(default_factory=dict)

    def __post_init__(self):
        for i in self.data:
            if i in self.counts:
                self.counts[i] += 1
            else:
                self.counts[i] = 1
    
    def most_common(self, n=0):
        counts = list(self.counts.items())
        counts.sort(key=lambda x: x[1], reverse=True)
        if n:
            return counts[:n]
        else:
            return counts



def most_common_ids(data):
    nums = [int(x) for x in data]
    counts = Counter(nums)
    return [x[0] for x in counts.most_common(3)]

def least_common_ids(data):
    nums = [int(x) for x in data]
    counts = Counter(nums)
    return [x[0] for x in counts.most_common()][-3:]


def solve(test):
    most_common = most_common_ids(test)
    out = 1
    for num in most_common:
        out *= num
    return out


def solve2(test):
    least_common = least_common_ids(test)
    out = 1
    for num in least_common:
        out *= num
    return out


## Testing
assert solve(test) == 186276
assert solve2(test) == 193050


## Solutions
print(f"Solution to part 1: {solve(raw)}")
print(f"Solution to part 2: {solve2(raw)}")

