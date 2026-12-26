#1
'''
names = ["Rahul", "Aman", "Ravi", "Kiran"]
print({i:len(i) for i in names})
'''
#Q2. Sirf un students ka dictionary banao jinke marks 35 ya usse zyada hain.
'''
students = {
    "Rahul": 85,
    "Aman": 30,
    "Ravi": 75,
    "Kiran": 25,
    "Priya": 90
}
print({i:j for i,j in students.items() if j>=35 })
'''
#Q3. Dictionary Comprehension – If Else
'''
numbers = [1, 2, 3, 4, 5, 6]
print({i:'Even' if i%2==0 else 'Odd' for i in numbers})
'''
#Q4. Do lists ko combine karke dictionary banao.
'''
keys = ["name", "age", "city"]
values = ["Rahul", 25, "Hyderabad"]
print({keys[i]:values[i] for i in range(len(keys))})
'''
#Q5. Nested Dictionary Comprehension
'''
students = [
    ["Rahul", 85],
    ["Aman", 30],
    ["Ravi", 75],
    ["Kiran", 90]
]
print({i[0]:i[1] for i in students})
'''
#Ab isi dictionary mein sirf un students ko include karo jinke marks 60 ya usse zyada hain.
'''
students = [
    ["Rahul", 85],
    ["Aman", 30],
    ["Ravi", 75],
    ["Kiran", 90]
]
print({i[0]:i[1] for i in students if i[1]>=60})
'''
#8Given dictionary ke har student's marks mein 10 bonus marks add karo.
'''
students = {
    "Rahul": 85,
    "Aman": 30,
    "Ravi": 75,
    "Kiran": 90
}
print({i:j+10 for i,j in students.items()})
'''
#Q8. Nested Dictionary + If-Else + Calculation
'''
students = {
    "Rahul": 85,
    "Aman": 30,
    "Ravi": 75,
    "Kiran": 45,
    "Priya": 90
}
print({i:'Pass' if j>=35 else 'Fail' for i,j in students.items()})
'''
#Given sentence mein har word kitni baar aaya hai, uska dictionary banao.
'''
sentence = "python java python c java python"

words = sentence.split()
##
##print({i: words.count(i) for i in set(words)})
print({i:sum(1 for j in words if j==i ) for i in set(words)})
'''
#
sentence = "apple banana apple mango banana apple"
word=sentence.split()
print({i:sum(1 for j in word if j==i) for i in set(word)})
