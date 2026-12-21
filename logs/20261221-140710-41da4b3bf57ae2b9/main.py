n = int(input())
a = []
snt = []
for i in range(2, n+1):
  if n%i == 0:
    a.append(i)
la_snt = True
for j in a:
  for k in range(2, a):
    if j%k == 0:
      la_snt = False
if la_snt == True:
  snt.append(j)
c = a - snt - snt
  
      

print(sum(c))
  