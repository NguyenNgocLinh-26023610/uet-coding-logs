A = input().strip()
B = input().strip()
C = input().strip()
D = input().strip()
dap_an = [(A, 'A'), (B, 'B'), (C,'C'), (D,'D')]
a = dap_an.sort()
ket_qua = []
for i in dap_an:
  ket_qua.append(i[1])
print(' '.join(ket_qua))
  

  