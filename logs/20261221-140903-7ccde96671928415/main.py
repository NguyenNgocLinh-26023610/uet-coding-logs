n = int(input())
a = []

for i in range(2, n+1):
  if n%i == 0:
    a.append(i)
la_snt = True
for j in a:
  for k in range(2, j):
    if j%k == 0:
      la_snt = False
if la_snt == True:
  a.remove(j)
 
  
      

print(sum(a))
  