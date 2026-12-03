#input
a = int(input('Masukan gaji per jam: '))
b = int(input('Masukan jam kerja dalam 1 minggu: '))
c = a*b*5
d = c*(14/100)
e = c-d
f = e*(10/100)
g = e*(1/100)
h = e-f-g
i = h*(25/100)
j = i*(30/100)
k = i*(70/100)
#output
print('pendapatan budi sebelum membayar pajak', c)
print('pendapatan budi sesudah membayar pajak',int(e))
print('pakaian dan aksesoris',int(f))
print('alat tulis',int(g))
print('sedekah',int(i))
print('yatim',int(j))
print('duafa', int(k))