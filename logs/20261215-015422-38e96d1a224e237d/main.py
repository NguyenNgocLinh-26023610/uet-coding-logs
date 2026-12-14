danh_sach = list(map(int, input().split()))
sum = 0
for i in range(1, len(danh_sach) - 1):
  if danh_sach[i] > danh_sach[i-1] and danh_sach[i] > danh_sach[i+1]:
    sum = sum + danh_sach[i]
print(sum)