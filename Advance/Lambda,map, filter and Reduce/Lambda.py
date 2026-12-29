##Q1. Lambda function se kisi number ka square nikalo.
'''
sq=lambda a:a*a
print(sq(9))
'''
##Q2. Do numbers mein se maximum number return karo.
'''
maximum= lambda a,b : a if a>b else b
print(maximum(40,50))
'''
##Q3. Ek number positive, negative ya zero hai, ye check karo.
'''
pos= lambda a: "Positive" if a> 0 else 'Zero' if a==0 else "Negative"
print(pos(78))
'''
##Q4. Lambda se check karo ki number Even hai ya Odd.
'''
check=lambda a: 'Even' if a%2==0 else 'Odd'
print(check(45))
'''
##Q5. Lambda se 3 numbers mein se maximum number find karo.
'''
check=lambda a,b,c:a if a>b and a>c else b if b>a and b>c else c
print(check(45,78,69))
'''
##Q6. Lambda se string ko reverse karo.
'''
rev = lambda a:a[::-1]
print(rev("Python"))
'''
