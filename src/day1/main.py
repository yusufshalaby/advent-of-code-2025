from collections import Counter

with open("src/day1/test.txt", "r") as f:
    l = f.read().splitlines()
test = [int(n) for n in l]

with open("src/day1/input.txt", "r") as f:
    l = f.read().splitlines()
input = [int(n) for n in l]


def part1(nums):
    counts = Counter(nums)
    ans = 1
    for k, v in counts.most_common(3):
        ans *= k
    return ans

def part2(nums):
    counts = Counter(nums)
    ans = 1
    for k,v in counts.most_common()[-3:]:
        ans*=k
    return ans


print(part2(input))


