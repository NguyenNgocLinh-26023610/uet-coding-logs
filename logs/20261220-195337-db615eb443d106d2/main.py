N = int(input())
a = []
snt = []
for i in range(2, N):
  la_snt = True
  for j in range(2, i):
    if i%j == 0:
      la_snt = False
      break
  if la_snt == True:
     snt.append(i)

for m in range(2,N):
  if m not in snt:
    a.append(m)

ket_qua = []
tam = []
for x in a:
  if not tam  or x == tam[-1] + 1:
    tam.append(x)
  else:
    ket_qua.append(tam)
    tam = [x]
if tam:
  ket_qua.append(tam)
b = max(ket_qua, key = len)   
print(', '.join(map(str, b)))

  