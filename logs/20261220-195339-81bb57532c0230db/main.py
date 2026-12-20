mang = list(map(int, input().split()))
k = int(input())
for i in range(len(mang)):
  if len(str(mang[i])) == k:
    for j in range(i+1, len(mang)):
      if len(str(mang[j])) == k:
        if mang[i] > mang[j]:
          mang[i], mang[j] = mang[j], mang[i]
print(" ".join(map(str, mang)))