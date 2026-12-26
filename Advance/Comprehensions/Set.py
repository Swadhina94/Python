#Q1. Given list se unique numbers ka set banao.
'''
numbers = [10, 20, 10, 30, 20, 40, 50, 30]
print({i for i in numbers})
'''
#Q2. List se unique even numbers nikalo.
'''
numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6, 8]
print({i for i in numbers  if i%2==0})
'''
#Q3. Har word ki unique length nikalo.
'''
words = ["apple", "bat", "mango", "cat", "orange", "kiwi"]
print({len(i) for i in words})
'''
#Q4. Given list se unique prime numbers nikalo.
'''
numbers = [2, 3, 4, 5, 7, 8, 9, 11, 13, 15, 3, 5]
print({i for i in numbers if  all(i%j!=0 for j in range(2,i))})
'''
#Q5. Har word ke unique vowels nikalo.
'''
words = ["apple", "banana", "orange", "grapes"]
print({j for i in words for j in i if j in 'AEIOUaeiou'})
'''
#Q6. Nested list se unique numbers nikalo.
'''
numbers = [[1, 2, 3], [2, 3, 4], [4, 5, 6]]
print({j for i in numbers for j in i})
'''
#Q7. Common elements
'''
list1 = [1, 2, 3, 4, 5, 6]
list2 = [4, 5, 6, 7, 8, 9]
print({i for i in list1 if i in list2})
'''
#8Unique characters from sentences
'''
sentence = "python programming"
print({i for i in sentence})
'''
