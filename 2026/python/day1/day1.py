from collections import defaultdict


with open("input.txt") as f:
    nums = [int(line.strip()) for line in f.readlines()]
occ = defaultdict(int)
for n in nums:
    occ[n] += 1
nums.sort(key=lambda x: occ[x], reverse=True)
nums = list(dict.fromkeys(nums))
print(nums[0] * nums[1] * nums[2])
