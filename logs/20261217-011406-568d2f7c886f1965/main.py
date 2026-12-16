nums = eval(input())
m = int(input())
for i, j in range(len(nums)):
  a = sum(nums[i:j]) % m
b = sorted(a)
print(b)
  

