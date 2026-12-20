mang = list(map(int, input().split()))
for i in range(len(mang)):
  if mang[i] % 2 != 0:
    for j in range(i+1, len(mang)):
      if mang[j] % 2 != 0:
        if mang[i] > mang[j]:
          mang[i], mang[j] = mang[j], mang[i]
print(' '.join(map(str, mang)))
    
    