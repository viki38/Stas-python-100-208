st1 = {1, 3, 6, 8}
st2 = {5, 8, 4, 2}
st3 = {4, 7, 3, 1}
res = (st1 - st3) & st2
print(res)


st01 = {4, 2, 6, 10}
st02 = {1, 6, 3, 2}
st03 = {5, 8}
st04 = {6, 3, 1}
di = st01.difference(st02)
uni = st03.union(st04)
tst = di.intersection(uni)
print(di)       
print(uni) 
print(tst)        
