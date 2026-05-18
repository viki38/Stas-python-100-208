#1
tst = 42

if isinstance(tst, int):
    print('integer')

#2
tst = 3.14

if isinstance(tst, float):
    print('float')

#3
tst = "Hello World"

if isinstance(tst, str):
    print('string')

#4
tst = {'name': 'Stas', 'age': 18}

if isinstance(tst, dict):
    print('dictionary')

#5
tst = {1, 2, 3}

if isinstance(tst, set):
    print('set')

#6
tst = (1, 2, 3)

if isinstance(tst, tuple):
    print('tuple')

#7
tst = [1, 2, 3]

if isinstance(tst, list):
    print('list')
