st1 = {'1', '3', '5'}
st2 = {'6', '8', '1', '3'}
res = st1.difference(st2)
print(res)

st3 = {'a', 'b', 'c', 'd', 'e'}
st4 = {'d', 'e', 'f', 'g', 'h'}
res1 = st4.difference(st3)
print(res1)

st1 = {1, 3, 6, 8}
st2 = {5, 8, 10, 2}
st3 = {12, 7, 3, 1}
st4 = st1 - st2
tst = st4 & st3
print(st4)        
print(tst) 
