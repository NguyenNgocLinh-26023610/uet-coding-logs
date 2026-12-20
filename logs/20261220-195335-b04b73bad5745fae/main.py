mang_1 = list(map(int, input().split()))
mang_2 = list(map(int, input().split()))
a = []
for i in range(len(mang_1)):
  a.append(mang_1[i])
for j in range(len(mang_2)):
  a.append(mang_2[j])

for i in range(len(mang_1) - 1):
  if mang_1[i] < mang_1[i+1]:
    b = sorted(a)

  else:
    b = sorted(a, reverse = True)
print(' '.join(map(str, b)))
