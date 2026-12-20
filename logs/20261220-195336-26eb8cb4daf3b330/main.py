N, T = map(int, input().split())
c = range(1, T)
a = [1,3,5,7,8,10,12]
b = [4,6,9,11]
ngay__le = []
ngay__chan = []

if N < 0 or N > 31 or T < 0 or T > 12:
  print("invalid")

else:
  
  if T != 2 and T != 1:
    for i in c:
      if i in a:
        ngay_le = 31
        ngay__le.append(i)
      if i in b:
        ngay_chan = 30
        ngay__chan.append(i)
    m = len(ngay__le)
    n = len(ngay__chan)
    ngay_thu = m*31 + n*30 + N + 29
  if T == 2: 
    ngay_thu = 1*31 + N
  if T == 1:
    ngay_thu = N
  print(ngay_thu)
  
    

  
  