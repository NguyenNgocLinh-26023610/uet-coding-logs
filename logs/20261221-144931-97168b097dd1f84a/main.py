n = int(input())
a = []
for i in range(n,0,-1):
  if i < 2:
    continue
  else:
    if n % i == 0:
      s_n_t = True
      for j in range(2,i):
        if i%j == 0:
          s_n_t = False
          break
      if s_n_t == True:
        a.append(i)
print(a[1])
        break
           
          
      
    
    
        
    
    
      
      