chu_in = input()
if ord(chu_in) >= 65 and ord(chu_in) <= 90:
  chu_thuong = ord(chu_in) + 32
  print(chr(chu_thuong))
else:
  print("None")