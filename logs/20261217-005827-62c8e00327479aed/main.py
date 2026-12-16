nums = eval(input())

ds_sau = []
a = []
for i in range(0, len(nums)):
  for j in range(i + 1, len(nums)):
    if nums[i] > nums[j]:
      a.append(nums[j])
    else: Pass
  b = len(a)
  ds_sau.append(b)
print(ds_sau)
      

    
  
  
    
       
       
  
