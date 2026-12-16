nums = eval(input())
m = int(input())
b = []
for i, j in range(len(nums)):
  a = sum(nums[i:j]) % m
  b.append(a)



print(max(b))
  

