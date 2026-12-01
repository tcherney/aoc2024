from collections import defaultdict

def day1_part1(file_name="input.txt"):
    with open(file_name) as f:
        nums = [int(line.strip()) for line in f.readlines()]
    occ = defaultdict(int)
    for n in nums:
        occ[n] += 1
    nums.sort(key=lambda x: occ[x], reverse=True)
    nums = list(dict.fromkeys(nums))
    print(nums[0] * nums[1] * nums[2])

def day1_part2(file_name="input.txt"):
    with open(file_name) as f:
        nums = [int(line.strip()) for line in f.readlines()]
    occ = defaultdict(int)
    for n in nums:
        occ[n] += 1
    nums.sort(key=lambda x: occ[x])
    nums = list(dict.fromkeys(nums))
    print(nums[0] * nums[1] * nums[2])

if __name__ == "__main__":
    day1_part1()
    day1_part2()