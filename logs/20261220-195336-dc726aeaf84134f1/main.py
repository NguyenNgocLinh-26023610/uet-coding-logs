day = list(map(int, input().split()))
a = []
for x in day:
  if not a or x >= a[-1]:
    a.append(x)
print(" ".join(map(str, a)))

  
  
  
  
  
