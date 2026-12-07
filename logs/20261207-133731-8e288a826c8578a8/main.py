def factorial(n: int) -> int:
    # Add your code here
  tich = 1
  for i in range(1, n+1):
    tich = tich*i
  return tich
     
  

n = int(input())
print(factorial(n))