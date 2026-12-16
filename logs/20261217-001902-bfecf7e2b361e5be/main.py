danh_sach = eval(input())
ds = []
for i in range(len(danh_sach)):
  for j in range(len(danh_sach[i])):
    a = danh_sach[i]
    if a[j] not in ds:
      ds.append(a[j])
    
      
    
print(sorted(ds))
  