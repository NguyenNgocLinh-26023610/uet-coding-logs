def sum_of_digits(n: int) -> int:
    # Add your code here
  total  = 0
  so_chu_so = len(str(n))
  for i in range(so_chu_so):
    total = total + n%10
    n = n // 10
  return total
  

n = int(input())
print(sum_of_digits(n))