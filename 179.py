#1
txt = 'ABCDE'
result = txt.lower()
print(result)

#2
txt = 'abcde'
result = txt.upper()
print(result)

#3
txt = 'abcde'
result = txt.capitalize()
print(result)

#4
txt = 'word1 word2 word3'
result = txt.title()
print(result)

#5
txt = 'ABC def'
res= txt.swapcase()
print(res)

#6
lst = ['ab', 'Cd', 'eF']
result = [word.capitalize() for word in lst]
print(result)

#7
us = {'Alice': 'ALICE@MAIL.COM', 'Bob': 'bob@GMAIL.COM', 'Charlie': 'CHARLIE@YAHOO.COM'}
for key in us:
    us[key] = us[key].lower()
print(us)
