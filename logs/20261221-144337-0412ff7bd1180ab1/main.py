n = int(input())
for i in range(n,0,-1):
  if i < 2:
    continue
  else:
    if n % i == 0:
      snt == True
      for j in range(2,i):
        if i%j == 0:
          snt == False
          break
      if snt == True:
        max(i)
        break
           
          
      
    
    
        
    
    
      
      