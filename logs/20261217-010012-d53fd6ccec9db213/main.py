nums = eval(input())

ds_sau = []

for i in range(0, len(nums)):
  a = []
  for j in range(i + 1, len(nums)):
    if nums[i] > nums[j]:
      a.append(nums[j])
    
  b = len(a)
  ds_sau.append(b)
print(ds_sau)
      

    
  
  
    
       
       
  
