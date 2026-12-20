mang = list(map(int, input().split()))
so_bi_xoa = []
for i in range(len(mang)):
  if mang.count(mang[i]) != mang[i]:
    so_bi_xoa.append(mang[i])
b = so_bi_xoa.copy()
for j in set(so_bi_xoa):
  dem = so_bi_xoa.count(j) 
  if dem > j:
    for k in range(j):
  
    
      b.remove(j)



print(len(b))
    
  
  
  
  
