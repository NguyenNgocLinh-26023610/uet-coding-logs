n = int(input())
a = []
a.sort()
la_snt = True
if n >= 2:
  for i in range(2, n):
    if n%i == 0:
      for j in range(2, i):
        if i%j == 0:
          la_snt = False
        if la_snt == True:
          a.append(i)
    if a: 
      a.append(i)
print(a[-1]
        
    
    
      
      