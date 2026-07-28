# Check if a Number is Positive
num= int(input('enter the number'))
if num>0:
    print('positive')

# Check if a Number is Even
num =int(input('enter the number'))
if num%2==0:
    print('even')

# Check if a Number is Greater than 100
num =int(input('enter the number'))
if num>100:
    print('number is greater than 100')

# Check Voting Eligibility Based on Age
age = int(input('enter the age'))
if age>=18:
    print('eligible')

# Check Divisibility by 5
num =int(input('enter the number'))
if num%5==0:
    print('number is divisible by 5')

# Check if a Number Lies Between 10 and 50
num=int(input('enter the number'))
if  10<=num<=50:
    print('number is between 10 and 50')

# Check Pass or Fail (Marks >= 40)
num =int(input('enter the number'))
if num>=40:
    print('pass')

# Check if a Number is Negative
num =int(input('enter the number'))
if num<0:
    print('negative')

# Check Voting Eligibility Using Age and Citizenship
age=int(input('enter the age'))
citizen =input('citizonship').lower()
if age>=18 and citizen=='indian':
    print('person can vote')

# Validate Username and Password
username=input('enter the username')
password=input('enter the password')
if username=='sagar' and password=='xyz123':
    print('valid login')

# Check Even or Odd Number
num= int(input('enter the number'))
if num%2==0:
    print('even')
else:
    print('odd')

# Check Positive or Negative Number
num =int(input('enter the number'))
if num<0:
    print('negative')
else:
    print('positive')

# Check Driving Eligibility
age =int(input('enter the age'))
if age>=18:
    print('eligible to drive')
else:
    print('not eligible to drive')


# Check if a Number is Greater than 50
num =int(input('enter the number'))
if num>50:
    print('greater than 50')
else:
    print('not greater than 50')


# Check Leap Year
year= int(input('enter the year'))
if (year%400==0) or (year%4==0 and year%100!=0):
 print('leap year')
else:
 print('not a leap year')


# Check Divisibility by Both 3 and 5
num =int(input('enter the number'))
if num%3==0 and num%5==0:
    print('number is divisible 3 and 5 both')


# Check if a Number Lies Between 1 and 100
num =int(input('enter the number'))
if   1<=num<=100:
    print('number is lies between 1 and 100')
else:
    print('number not lies between 1 and 100')


# Check Pass or Fail Using Marks
marks =int(input('enter the marks'))
if marks >= 40:
    print('pass')
else:
    print('fail')


# Check if a Number is a Multiple of 7
num=int(input('enter the number'))
if num%7==0:
    print('number is multiple of 7')
else:
    print('number is not multiple of 7')


# Check Club Entry Eligibility Using Age and ID
age =int(input('enter the age'))
has_id=input('Do you have an id?, yes/no')
if age >= 21 and 'has_id'=='yes':
    print('can enter in the club')
else:
    print('can not enter in the club')


# Check Whether a Character is a Vowel or Consonant
char=input('enter the character')
vowel='aeiouAEIOU'
if char in vowel:
    print('vowel')
else:
    print('not vowel')