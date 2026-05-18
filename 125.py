#1
st1 = {'x', '1', 'y', '2', 'z'}
st2 = {1, 2, 3, 4, 5, 6}
len1 = len(st1)
len2 = len(st2)
if len1 > len2:
    print('st2')
else:
    print('st1')


#2
num1 = 12345
num2 = 12321
print(num1 == num2)

di1 = set(str(num1))
di2 = set(str(num2))


res = di2.issubset(di1)
print(res)


#3
tst01 = 34
tst02 = [1, 2, 5]
tst03 = (6, 7, 8)
ele = []
ele.extend(str(tst01))
ele.extend(map(str, tst02))
ele.extend(map(str, tst03))
res_set = set(ele)
print(res_set) 


#4
st = {'18', '24', '34', '47', '81', '63'}
tst1 = '34'
tst2 = ('81', '12', '46')
res = tst1, tst2 == st
print(res)


#5
num1 = 12345
num2 = 45123

num01 = set(str(num1))
num02 = set(str(num2))
res = num01 == num02

print(res)


#6
num3 = 12345
num4 = 45678
str1 = str(num3)
str2 = str(num4)
res = set(str1) & set(str2)
print(res)

#7
st10 = {'ab', 'b', 'ce', 'de', 'd'}
st20 = {'ef', 'd', 'ab', 'bc'}
st30 = {'a', 'g', 'b', 'c'}
res = st10.difference(st20)
result_set = st20.union(st30)
print(res) 