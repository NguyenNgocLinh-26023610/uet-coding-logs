day_so = list(map(int, input().split()))
Tang = True
Giam = True
for i in range(len(day_so) - 1):
  if day_so[i] >= day_so[i+1]:
    Tang = False
  if day_so[i] <= day_so[i+1]:
    Giam = False
if Tang:
  print("Tang")
elif Giam:
  print("Giam")
else:
  print("Vo danh")