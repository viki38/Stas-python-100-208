#1
tst = {'1': 'a', '2': 'b', '3': 'c', '4': 'd'}
res1 = []
counter = 0
for key in tst:
    if counter < 3:
        res1.append(counter)
        res1.append(tst[key])
        counter += 1
print(res1)

#2
res2 = ''
for i in range(2, 21, 2):
    res2 += str(i)
print(res2)

#3
for i in range(99, 0, -2):
    print(i)

#4
lst4 = []
for _ in range(10):
    lst4.append('x')

print(lst4)

#5
alpha = set()
for i in range(10):
    alpha.add(chr(ord('a') + i))

print(alpha)

#6
numb6 = (3, 7, 12, 9, 1, 8, 4, 6)
for num in numb6:
    if 5 < num < 10:
        print(num)

#7
txt = "example string"
fou = False
for char in txt:
    if char == 'c':
        fou = True
        break
if fou:
    print("Буква 'c' есть в строке.")
else:
    print("Буквы 'c' нет в строке.")

#8
numb8 = [10, 20, 30, 40, 50]
total = 0
count = 0
for num in numb8:
    total += num
    count += 1
average = total / count
print(average)

#9
numb9 = [-5, -3, -1, 4, 6, 8]
for num in numb9:
    if num > 0:
        print(f"Первое положительное число: {num}")
        break
    else:
        print(num)

#10
users = {
    'user1': {'name': 'Alex', 'surname': 'al', 'age': 19},
    'user2': {'name': 'Odsrun', 'surname': 'vl', 'age': 18},
    'user3': {'name': 'Temir', 'surname': 'kb', 'age': 18}
}
for key, value in users.items():
    print((key, value))

#11
users2 = {
    'user1': {'name': 'Aidyn', 'surname': 'dg', 'age': 17},
    'user2': {'name': 'Chingis', 'surname': 'ch', 'age': 19},
    'user3': {'name': 'Aur', 'surname': 'vd', 'age': 17}
}
for user in users2.values():
    print(user['name'].capitalize())