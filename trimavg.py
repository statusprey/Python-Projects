def trimavg(numbers):
  nums = sorted(numbers)
  trimmed = nums[1: -1]
  return sum(trimmed) / len(trimmed)
print(trimavg([10, 25, 5, 15, 20]))