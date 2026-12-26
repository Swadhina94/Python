#create a new list containing the cubes of all numbers.
'''
number=[1,2,3,4,5]
print([i**3 for i in number])
'''
#Create a new list containing the length of each fruit name.
'''
names = ["apple", "banana", "mango", "orange"]
print([len(i) for i in names])
'''
#Create a new list by adding 100 to each number.
'''
numbers = [10, 20, 30, 40, 50]
print([i+100 for i in numbers])
'''
#List comprehension use karke sirf 20 se greater numbers print karo.
'''
numbers = [10, 15, 20, 25, 30, 35, 40]
print([i for i in numbers if i>20])
'''
#Sirf odd numbers ke squares print karo
'''
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print([i**2 for i in numbers if i%2==1])
'''
#Sirf un names ko select karo jinki length 4 se greater hai.
'''
names = ["Rahul", "Aman", "Raj", "Kiran", "Sai"]
print([i for i in names if len(i)>4])
'''
#Even numbers ke liye "Pass" aur odd numbers ke liye "Fail" print karo.
'''
numbers = [1, 2, 3, 4, 5, 6]
print(['Pass' if i %2 ==0 else 'Fail' for i in numbers ])
'''
#Marks 35 ya usse zyada hain toh "Pass", warna "Fail".
'''
marks = [90, 25, 65, 30, 45]
print(['Pass ' if i >=35 else 'Fail' for i in marks])
'''
#Numbers positive hain toh "Positive", otherwise "Negative".
'''
numbers = [10, -5, 20, -8, 0]
print(["Positive" if i>0 else "Negative" for i in numbers])
'''
#
'''
numbers = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print([i for j in numbers for i in j])
'''
#
'''
numbers = [[10, 20], [30, 40], [50, 60]]
print([i for j in numbers for i in j])
'''
#
'''
numbers = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print([i for j in numbers for i in j if i%2==0])
'''
#
'''
numbers = [[1, 2], [3, 4], [5, 6]]
print([i**2 for j in numbers for i in j ])
'''
#Sirf odd numbers ke squares print karo.
'''
numbers = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print([i**2 for j in numbers for i in j if i%2==1])
'''
#
'''
numbers = [[1, 2, 3], [4, 5, 6]]
print(['Even' if i%2==0 else "Odd" for j in numbers for i in j])
'''
#
'''
students = [
    ["Rahul", 85],
    ["Aman", 30],
    ["Ravi", 75],
    ["Kiran", 25]
]
print([i[0] for i in students if i[1]>=35 ])
'''
#Prime numbers filter
'''
numbers = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15]
print([ i for i in numbers if  all(i%j!=0 for j in range(2,i))] )
'''
#Given list mein se sirf palindrome words select karo.
'''
words = ["madam", "python", "level", "hello", "radar", "world"]
print([j for j in words if j[::-1]==j])
'''
#Given list mein se Armstrong numbers filter karo.
'''
def is_arm(n):
    p=len(str(n))
    total=0
    temp=n

    while temp >0:
        ld=temp%10
        total+=ld**p
        temp//=10
    return total == n
numbers = [1, 2, 3, 10, 153, 370, 371, 407, 500]
print([i for i in numbers if is_arm(i)])
'''
# Given list mein se Perfect Numbers filter karo.

numbers = [6, 10, 28, 12, 496, 20, 8, 335]
##li=[]
##for i in numbers:
##    sum=0
##    for j in range(1,i):
##        if i%j==0:
##            sum+=j
##    if sum==i:
##        li.append(i)
##print(li)
        
print([i for i in numbers if sum(j for j in range(1,i)if i%j==0 )==i])


##Strong Number
'''
def strong(n):
    temp=n
    total=0
    while temp >0:
        fac=1
        ld=temp%10
        for i in range(1,ld+1):
            fac*=i
        total+=fac
        temp//=10
    return total==n             

numbers = [1, 2, 145, 123, 40585, 100, 25]
print([i for i in numbers if strong(i)])

'''
#Automorphic Numbers




















