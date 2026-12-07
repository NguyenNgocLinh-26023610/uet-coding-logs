def is_prime_number(x:int) -> bool:
    # Add your code here
  x_la_so_nguyen_to = True
  if x == 1 or x == 0:
    return False
  
  for i in range(2, x):
    
    if x%i == 0:
      return False
      
  if x_la_so_nguyen_to == True:
    return True
    

x = int(input())
print(is_prime_number(x))