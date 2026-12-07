def is_perfect_number(x:int) -> bool:
    # Add your code here
  x_la_so_nguyen_duong_hoan_hao = True
  sum = 0
  for i in range(1, x):
    if x%i == 0:
      sum = sum + i
  if sum == x:
   return True
  else:
    return False
  

x = int(input())
print(is_perfect_number(x))