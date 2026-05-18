st1 = {'1', '2', '3', '4', '5', '6'}
txt = '123456'
res = st1.issubset(txt)
print(res)


st2 = {'ab', 'cd', 'ef'}
tlp = ('ab', 'cd', 'ef')
res = st2.issubset(tlp)
print(res)


st3 = {1, 2, 3, 4, 5}
st4 = {1, 2, 3}
res = st3.issubset(st4)
print(res)