nums = eval(input())
m = int(input())
b = []
for i in range(len(nums)):
  for j in range(i+1, len(nums) + 1):
    
    
    a = sum(nums[i:j]) % m
    b.append(a)



print(max(b))
  

