
#Q1) Check Whether a Number is Even or Odd
print("Q1) Check Whether a Number is Even or Odd")

num1 = int(input("Enter a number: "))
if num1 % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


#Q2) Find the Largest of Three Numbers
print("Q2) Find the Largest of Three Numbers")

a2 = int(input("Enter first number: "))
b2 = int(input("Enter second number: "))
c2 = int(input("Enter third number: "))

if a2 >= b2 and a2 >= c2:
    print("Largest:", a2)
elif b2 >= a2 and b2 >= c2:
    print("Largest:", b2)
else:
    print("Largest:", c2)


#Q3) Check Whether a Number is Prime
print("Q3) Check Whether a Number is Prime")

num3 = int(input("Enter a number: "))
prime3 = True

if num3 <= 1:
    prime3 = False
else:
    for i3 in range(2, int(num3 ** 0.5) + 1):
        if num3 % i3 == 0:
            prime3 = False
            break

if prime3:
    print("Prime Number")
else:
    print("Not a Prime Number")


#Q4) Print Fibonacci Series up to N Terms
print("Q4) Print Fibonacci Series up to N Terms")

n4 = int(input("Enter number of terms: "))
a4, b4 = 0, 1

for i4 in range(n4):
    print(a4, end=" ")
    a4, b4 = b4, a4 + b4

print()


#Q5) Find Factorial of a Number Using a Loop
print("Q5) Find Factorial of a Number Using a Loop")

num5 = int(input("Enter a number: "))
fact5 = 1

if num5 < 0:
    print("Factorial is not defined for negative numbers")
else:
    for i5 in range(1, num5 + 1):
        fact5 *= i5
    print("Factorial:", fact5)


#Q6) Reverse a String Without Using Slicing
print("Q6) Reverse a String Without Using Slicing")

str6 = input("Enter a string: ")
rev6 = ""

for ch6 in str6:
    rev6 = ch6 + rev6

print("Reversed String:", rev6)


#Q7) Check Whether a String is a Palindrome
print("Q7) Check Whether a String is a Palindrome")

str7 = input("Enter a string: ")
rev7 = ""

for ch7 in str7:
    rev7 = ch7 + rev7

if str7.lower() == rev7.lower():
    print("Palindrome")
else:
    print("Not a Palindrome")


#Q8) Count Vowels and Consonants in a String
print("Q8) Count Vowels and Consonants in a String")

str8 = input("Enter a string: ")
vowels8 = 0
consonants8 = 0

for ch8 in str8.lower():
    if ch8.isalpha():
        if ch8 in "aeiou":
            vowels8 += 1
        else:
            consonants8 += 1

print("Vowels:", vowels8)
print("Consonants:", consonants8)


#Q9) Find the Sum of All Elements in a List
print("Q9) Find the Sum of All Elements in a List")

list9 = list(map(int, input("Enter list elements separated by space: ").split()))
sum9 = 0

for num9 in list9:
    sum9 += num9

print("Sum:", sum9)


#Q10) Find Largest and Smallest Element Without Using Max or Min
print("Q10) Find Largest and Smallest Element Without Using Max or Min")

list10 = list(map(int, input("Enter list elements separated by space: ").split()))

largest10 = list10[0]
smallest10 = list10[0]

for num10 in list10:
    if num10 > largest10:
        largest10 = num10
    if num10 < smallest10:
        smallest10 = num10

print("Largest Element:", largest10)
print("Smallest Element:", smallest10)


#Q11) Remove Duplicate Elements from a List
print("Q11) Remove Duplicate Elements from a List")

list11 = list(map(int, input("Enter list elements separated by space: ").split()))
unique11 = []

for num11 in list11:
    if num11 not in unique11:
        unique11.append(num11)

print("List Without Duplicates:", unique11)


#Q12) Count Frequency of Each Element Using Dictionary
print("Q12) Count Frequency of Each Element Using Dictionary")

list12 = list(map(int, input("Enter list elements separated by space: ").split()))
freq12 = {}

for num12 in list12:
    if num12 in freq12:
        freq12[num12] += 1
    else:
        freq12[num12] = 1

print("Element Frequencies:", freq12)


#Q13) Find the Second Largest Number in a List
print("Q13) Find the Second Largest Number in a List")

list13 = list(map(int, input("Enter list elements separated by space: ").split()))
unique13 = []

for num13 in list13:
    if num13 not in unique13:
        unique13.append(num13)

unique13.sort(reverse=True)

if len(unique13) >= 2:
    print("Second Largest:", unique13[1])
else:
    print("Second Largest Element Does Not Exist")


#Q14) Sort a List Without Using Sort or Sorted
print("Q14) Sort a List Without Using Sort or Sorted")

list14 = list(map(int, input("Enter list elements separated by space: ").split()))

for i14 in range(len(list14)):
    for j14 in range(0, len(list14) - i14 - 1):
        if list14[j14] > list14[j14 + 1]:
            list14[j14], list14[j14 + 1] = list14[j14 + 1], list14[j14]

print("Sorted List:", list14)


#Q15) Return Only Even Numbers from a List Using Function
print("Q15) Return Only Even Numbers from a List Using Function")

def even_numbers15(numbers):
    result15 = []
    for num15 in numbers:
        if num15 % 2 == 0:
            result15.append(num15)
    return result15

list15 = list(map(int, input("Enter list elements separated by space: ").split()))
print("Even Numbers:", even_numbers15(list15))


#Q16) Find Frequency of Each Character in a String
print("Q16) Find Frequency of Each Character in a String")

str16 = input("Enter a string: ")
freq16 = {}

for ch16 in str16:
    if ch16 in freq16:
        freq16[ch16] += 1
    else:
        freq16[ch16] = 1

print("Character Frequencies:", freq16)


#Q17) Check Whether Two Strings are Anagrams
print("Q17) Check Whether Two Strings are Anagrams")

str17a = input("Enter first string: ")
str17b = input("Enter second string: ")

str17a = str17a.replace(" ", "").lower()
str17b = str17b.replace(" ", "").lower()

if sorted(str17a) == sorted(str17b):
    print("Anagrams")
else:
    print("Not Anagrams")


#Q18) Find All Duplicate Values in a List
print("Q18) Find All Duplicate Values in a List")

list18 = list(map(int, input("Enter list elements separated by space: ").split()))
duplicates18 = []
seen18 = []

for num18 in list18:
    if num18 in seen18:
        if num18 not in duplicates18:
            duplicates18.append(num18)
    else:
        seen18.append(num18)

print("Duplicate Values:", duplicates18)


#Q19) Find the Longest Word in a Sentence
print("Q19) Find the Longest Word in a Sentence")

sentence19 = input("Enter a sentence: ")
words19 = sentence19.split()
longest19 = ""

for word19 in words19:
    if len(word19) > len(longest19):
        longest19 = word19

print("Longest Word:", longest19)


#Q20) Student Marks, Total, Percentage, Grade and Pass or Fail
print("Q20) Student Marks, Total, Percentage, Grade and Pass or Fail")

total20 = 0

for i20 in range(1, 6):
    marks20 = float(input("Enter marks for subject " + str(i20) + ": "))
    total20 += marks20

percentage20 = total20 / 5

print("Total Marks:", total20)
print("Percentage:", percentage20, "%")

if percentage20 >= 90:
    grade20 = "A"
elif percentage20 >= 80:
    grade20 = "B"
elif percentage20 >= 70:
    grade20 = "C"
elif percentage20 >= 60:
    grade20 = "D"
elif percentage20 >= 40:
    grade20 = "E"
else:
    grade20 = "F"

print("Grade:", grade20)

if percentage20 >= 40:
    print("Result: PASS")
else:
    print("Result: FAIL")
