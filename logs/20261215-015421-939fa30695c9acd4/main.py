dong_1 = list(map(int, input().split()))
dong_2 = list(map(int, input().split()))
a = []
for i in dong_1:
  if i in dong_2 and i not in a:
    a.append(i)
print(a)