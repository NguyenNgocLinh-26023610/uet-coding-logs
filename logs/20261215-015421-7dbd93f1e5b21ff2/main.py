items = input().split()
d = {items[i]: int(items[i + 1]) for i in range(0, len(items), 2)}
k = int(input())
a = {}
for key, value in d.items():
  if value > k:
    a[key] = value
print(a)