danh_sach = list(map(str, input().split()))
dem = {}
for i in danh_sach:
  if i in dem:
    dem[i] = dem[i] + 1
  else:
    dem[i] = 1
print(dem)
  