#Q1Given list mein se sirf even numbers filter karo:
'''
numbers = [10, 15, 20, 25, 30, 35, 40]
print(list(filter(lambda a : a%2==0,numbers)))
'''
#Q2. List mein se sirf odd numbers filter karo.
'''
numbers = [11, 20, 33, 42, 55, 60, 77]
print(list(filter(lambda a : a%2==1,numbers)))
'''
#Q3. List mein se 50 se greater numbers filter karo.
'''
numbers = [10, 55, 30, 80, 45, 90, 20]
print(list(filter(lambda a: a>=50, numbers)))
'''
#Q4. List mein se sirf 5 ya usse zyada length wale words filter karo.
'''
words = ["cat", "python", "java", "developer", "sql", "django"]
print(list(filter(lambda a : len(a)>=5,words)))
'''
#Q5. List mein se sirf palindrome words filter karo.
'''
words = ["madam", "python", "level", "java", "radar", "code"]
print(list(filter(lambda a : a==a[::-1] ,words)))
'''
#Q6. List mein se sirf woh numbers filter karo jo 3 aur 5 dono se divisible hain.
'''
numbers = [10, 15, 20, 30, 45, 50, 60, 75]
print(list(filter(lambda a: a%3==0 and a%5==0,numbers)))
'''
