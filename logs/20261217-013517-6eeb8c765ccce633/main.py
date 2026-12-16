nums = list(map(int, input().split()))
nums_s = sorted(nums)
a = []
c = []
for i in range(len(nums_s)):
  for j in range(i+1, len(nums_s)):
    if nums_s[j] - nums_s[i] == 1:
      a.append(nums_s[j])
      a.append(nums_s[i])
  b = len(a)
  c.append(b)
d = max(c)
print("Dãy hài hòa con dài nhất là ", d)
      
    
      
      
    