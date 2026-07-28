# Python Conditions (if, elif, else) - Practice Programs


# Positive, Negative, Zero
num =int(input('Enter the number: '))
if num>0:
 if num%2==0:
    print('Positive, even')
 else:
    print('Postive, odd')
elif num<0:
   print('Negative')
else:
   print('Zero')



# Even and Odd
a =float(input('Enter first number: '))
b =float(input('Enter second number: '))
c =float(input('Enter third number: '))

if a>b and a>c:
    print('a is greatest')
elif b>c and b>a:
    print('b is greatest')
else:
    print('c is greatest')


# Greatest of Three Numbers
marks =int(input('Enter the marks: '))
if 91<=marks<=100:
    print('Pass (O)')
elif 81<=marks<=90:
    print('Pass (A+)')
elif 71<=marks<=80:
 print('Pass (A)')
elif 61<=marks<=70:
 print('Pass (B+)')
elif 51<=marks<=60:
 print('Pass (B)')
else:
 print('Fail')



# Grade Calculator
marks =int(input('Enter the Marks: '))
if marks>=50:
    print('Pass')
    if marks>=91:
        print('Grade o')
    elif marks>=81:
        print('Grade A+')
    elif marks>=71:
        print('Grade A')
    elif marks>=61:
        print('Grade B+')
    elif marks>=51:
        print('Grade B')
    else:
       print('Fail')


# Voting Eligibility
age =int(input('Enter the age: '))
nationality =input('Enter the nationality: ')
vote =input('First time voter? (Yes/No)')

if age>=18:
    if nationality=="indian":
        if vote =="Yes":
         print('Eligible for voting:')
    else:
        print('Not eligilbe for voting, NAtionality should be indian')
else:
    print('Not eligible for voting, Underage')



# Divisibility Checks
num =int(input('Enter the number: '))
if num%5==0:
    if num%10==0:
        print('Yes, divisible by 5 and 10')
    else:
        print('Divisible by 5 but not by 10')
else:
    print('Not divisble by 5')



# Vowel and Consonant
char =input('Enter the character: ')
if char.isalpha():
    if char.lower() in  ('a','e','i','o','u'):

        print('Yes this character is an alphabet and it is vowel')
    else:
        print('Yes this character is an alphabet and it is consonant')
else:
    print('This character is not an alphabet')


# Job Eligibility
age =float(input('Enter the age: '))
qual =input('Enter the qaulification: ')
if 20<=age<=40:
    if qual.lower() in ('b.tech','bca'):
        print('Yes, elgible for job')
    else:
        print('Not eligible for job, have not required qualification')
else:
    print('Not eligible not fulfill the age criteria')



# Check number range
num =int(input('Enter the number: '))
if num>50:
    if num>100:
        print('Number is greater than 50 and 100')
    else:
        print('Number is greater than 50 but not greater than 100 ')


# Check positive, negative or zero
num =int(input('Enter the number: '))
if num>0:
    print('positive')
elif num<0:
    print('Negative')
else:
    print('Zero')



# Student grade calculator
marks =int(input('Enter marks: '))
if 90<=marks<=100:
    print('A')
elif 80<=marks<=89:
    print('B')
elif 70<=marks<=79:
    print('C')
elif 60<=marks<=69:
    print('D')
elif marks<60:
    print('F')
else:
    print('Error')


# Display day name
day =int(input('Enter the day: '))
if day ==1:
    print('Monday')
elif day ==2:
    print('Tuesday')
elif day ==3:
    print('Wednesday')
elif day ==4:
    print('Thursday')
elif day ==5:
    print('Friday')
elif day ==6:
    print('Saturday')
elif day ==7:
    print('Sunday')
else:
    print('Invalid day')



# Find greatest of three numbers
a =int(input('Enter first number: '))
b =int(input('Enter second number: '))
c =int(input('Enter third number: '))

if a>b and a>c:
    print('a is greatest number')
elif b>c and b>a:
    print('b is greatest number')
else:
    print('c is greatest number')


# Check leap year
year =int(input('Enter a year: '))
if year%400==0 or year%4==0 and year%100!=0:
    print('Leap Year')
else:
    print('Not a leap year')


# Age category
age =int(input('Enter the age: '))
if 0<age<=14:
    print('Child')
elif 14<age<=20:
    print('Teen')
elif 20<age<=55:
    print('Adult')
else:
    print('Senior')


# Character type checker
char= input('Enter the character: ')
if char.isalpha():
    if char.lower() in 'aeiou':
        print('Vowel')
    else:
        print('Consonant')
elif char.isdigit():
    print('Digit')
else:
    print('Special Character')



# Simple calculator
op =input('Enter the operator (+,-,*,/): ')
num1 =int(input('Enter the first number: '))
num2 =int(input('Enter the second number: '))
if op== '+':
    print(num1+num2)
elif op== '-':
    print(num1-num2)
elif op=='*':
    print(num1*num2)
elif op=='/':
    if num2 !=0:
        print(num1/num2)
else:
    print('Invalid operator')



# Check divisibility
num =int(input('Enter the number: '))
if num%2==0:
    if num%3==0:
        if num%5==0:
            print('Number is divisible  by 2, 3 and 5')
        else:
            print('Number is divisible by 2 and 3 but not  by 5')
    else:
        print('Number is divisble by 2 but not by 3 and 5')
else:
    print('Number is not divisble by 2')



# Display month name
num =int(input('Enter the numeric value: '))
if num==1:
    print('January')
elif num==2:
    print('February')
elif num==3:
    print('March')
elif num==4:
    print('April')
elif num==5:
    print('May')
elif num==6:
    print('June')
elif num==7:
    print('July')
elif num==8:
    print('August')
elif num==9:
    print('September')
elif num==10:
    print('October')
elif num==11:
    print('November')
elif num==12:
    print('December')
else:
    print('Error')



# Triangle type checker
a =int(input('Enter the first side: '))
b =int(input('Enter the second side: '))
c =int(input('Enter the third side: '))

if a==b==c:
    print('Equilateral Triangle')
elif a==b or a==c or b==c:
    print('Isosceles Triangle')
else:
    print('Scalene Triangle')



# Display season
month =int(input('Enter the month: '))
if month in (10,11,12,1,2):
    print('Winter')
elif month in (3,4,5,6,7):
    print('Summer')
elif month in (8,9,10):
    print('Rainy')
else:
    print('Invalid Month')


# Electricity bill calculator
unit= float(input('Enter the unit consume: '))
if unit<50:
    bill =unit*5
    print('Bill is', bill)
elif unit<100:
    bill =unit*7
    print('Bill is', bill)
else:
    bill =unit*9
    print('Bill is', bill)



# Count digits
num =int(input('Enter the number: '))
if num<=9:
    print('One digit')
elif num<=99:
    print('Two digit')
elif num<=999:
    print('Three digit')
else:
    print('More than three digit')



# Student result
marks =int(input('Enter the marks: '))
if marks<=0 or marks>100:
    print('Invalid Marks')
elif 91<=marks<=100:
    print('Distinction')
elif 81<=marks<=90:
    print('First class')
elif 71<=marks<=80:
    print('Second class')    
elif 61<=marks<=70:
    print('Pass')
else:
    print('Fail')



# Percentage grading
per =int(input('Enter the percentage: '))
if per<0 or per>100:
    print('Invalid Percentage')
elif 91<=per<=100:
    print('Grade A')
elif 81<=per<=90:
    print('Grade B')
elif 71<=per<=80:
    print('Grade C')
elif 61<=per<=70:
    print('Grade D')
elif 51<=per<=60:
    print('Grade E')
elif 41<=per<=50:
    print('Grade F')
elif 31<=per<=40:
    print('Grade G')
elif 21<=per<=30:
    print('Grade H')
elif 11<=per<=20:
    print('Grade I')
elif 1<=per<=10:
    print('Grade J')
else:
    print('No Grade')
  


# Traffic light simulator
color =input('Enter the Traffic Light Color: ').lower()
if color=='green':
    print('Move')
elif color=='yellow':
    print('Move Slow')
elif color=='red':
    print('Stop')
else:
    print('Invalid')



# Temperature classification
temp =int(input('Enter the temperature: '))
if temp<10:
    print('Cold')
elif temp<=30:
    print('Moderate')
elif temp<=55:
    print('Hot')
else:
    print('Invalid')


# Check positive/negative even-odd
num =int(input('Enter the number: '))
if num==0:
    print('Zero')
elif num>=0 and num%2==0:
  print('Positive Even')
elif num>=0 and num%2!=0:
   print('Positive Odd')
elif num<1:
        print('Negative Number')



    
