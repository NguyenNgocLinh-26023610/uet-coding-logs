so = list(input())
a = sorted(so)
for i in range(len(a) - 1):
  a[i], a[i+1] = a[i+1], a[i]
a[1] = 
  
print("".join(map(str, a)))
  
    
