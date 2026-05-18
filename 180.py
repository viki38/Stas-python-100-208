#1
txt1 = 'a/b/c/d'
res1 = txt1.split('/')
print(res1)

#2
txt2 = 'a.b.c.d'
res2 = txt2.rsplit('.', 1)
print(res2)

#3
txt3 = 'ab%cd%'
res3= txt3.partition('%')
print(res3)

#4
txt4 = '2025-12-31'
res4 = txt4.rpartition('-')
print(res4)

#5
txt5 = '2025-12-31'
res5 = txt5.rpartition('-')
print(res5)

#6
lst6 = ['a', 'b', 'c', 'd']
res6 = ''.join(lst6)
print(res6)

#7
lst7 = ['2025', '31', '12']
res7 = '/'.join(lst7)
print(res7)

#8
lst8 = [1, 2, 3]
res8 = ''.join(map(str, lst8))
print(res8)
