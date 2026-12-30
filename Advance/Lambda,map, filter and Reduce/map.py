#Q1. Given list ke har number ka square nikalo using map().
'''
numbers = [2, 4, 6, 8, 10]
sq=map(lambda a:a*a , numbers)
print(list(sq))
'''
#Q2. Given list ke har number mein 10 add karo.
'''
numbers = [5, 10, 15, 20]
li=map(lambda a: a+10 , numbers)
print(list(li))
'''
#Q3. Har name ko uppercase mein convert karo.
'''
names = ["python", "java", "django", "sql"]
uper=map(lambda a:a.upper() ,names)
print(list(uper))
'''
#Q4. Har number ka cube nikalo.
'''
numbers = [1, 2, 3, 4, 5]
print(list(map(lambda a:a**3 , numbers)))
'''
#Q5. Celsius temperatures ko Fahrenheit mein convert karo.
'''
celsius = [0, 10, 20, 30, 40]
fah=map(lambda c:(c*(9/5))+32 , celsius )
print(list(fah))
'''
##Q6. Do lists ke corresponding elements ko add karo using map().
'''
list1 = [10, 20, 30, 40]
list2 = [1, 2, 3, 4]
print(list(map (lambda a,b :a+b ,list1,list2 )))
'''
