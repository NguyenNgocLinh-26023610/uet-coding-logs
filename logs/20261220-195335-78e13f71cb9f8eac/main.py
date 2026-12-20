day_so = list(map(int, input().split()))
k = int(input())
a = []
for i in range(len(day_so)):
  if len(str(day_so[i])) == k:
    a.append(day_so[i])
print(sum(a))
    
