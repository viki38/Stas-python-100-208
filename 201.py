#1
def func(num=5):
	return num * 2
print(func(2)) #=4
print(func(10)) #=20
print(func()) #=10

#2
def func(num1=1, num2=3):
	return num2 - num1
print(func(6, 10)) #=4
print(func(5)) #=-2
print(func()) #=2