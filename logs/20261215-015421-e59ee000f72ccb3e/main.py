danh_sach = tuple(map(int, input().split()))
a = ()
b = ()
for i in danh_sach:
  if i%2 == 0:
    a = a + (i,)
  else:
    b = b + (i,)
print(a)
print(b)
    