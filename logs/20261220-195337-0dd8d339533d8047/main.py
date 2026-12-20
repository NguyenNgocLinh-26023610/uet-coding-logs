van_ban = input()
a = []
c = []
for i in van_ban:
  if i.isdigit():
    a.append(i)
  else:
    if a:
      c.append(int(''.join(map(str,a))))
      a = []
if a:
  c.append(int(''.join(map(str,a))))


if len(c) != 0:
  tb = sum(c)/len(c)
print(sum(c), f"{tb:g}")

      
  
  
      
        
      
        
      
  
  
