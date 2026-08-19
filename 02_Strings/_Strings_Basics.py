# 1. Take a name and print Hello message
s = input('Enter the name: ')
print('Hello', s)


# 2. Take two numbers and print their sum
num1 = int(input('Enter the first number: '))
num2 = int(input('Enter the second number: '))
print('Sum of both the numbers is', num1 + num2)


# 3. Take a number and print it
num = int(input('Enter the number: '))
print('You entered the number', num)


# 4. Take first name and last name and print them in one line
first_name = input('Enter the first name: ')
last_name = input('Enter the last name: ')
print(first_name, last_name)


# 5. Take age and print it
age = int(input('Enter the age: '))
print('Your age is', age)


# 6. Take two numbers and print their difference
num1 = int(input('Enter first number: '))
num2 = int(input('Enter second number: '))
print('Difference is', num1 - num2)


# 7. Take a city name and print a welcome message
city = input('Enter the city name: ')
print(f'Welcome to the {city}')


# 8. Take a number and print its square
num = int(input('Enter the number: '))
print(f'{num * num}')


# 9. Take two values and print them in reverse order
a = int(input('Enter a: '))
b = int(input('Enter b: '))
print(f'{b} {a}')


# 10. Take a string and print it three times in separate lines
s = input('Enter a string: ')
print(s)
print(s)
print(s)


# 11. Take length and width and print the area
length = float(input('Enter length: '))
width = float(input('Enter width: '))
print('Area is', length * width)


# 12. Take a name and a course and print them in one line
name = input('Enter the name: ')
course = input('Enter the course: ')
print(f'{name} {course}')


# 13. Take a number and print its double
num = int(input('Enter the number: '))
print(f'Result: {num * 2}')


# 14. Take a word and print its first and last character
word = input('Enter the word: ')
print(word[0])
print(word[-1])


# 15. Take two numbers and print their product
num1 = int(input('Enter the first number: '))
num2 = int(input('Enter the second number: '))
print(num1 * num2)


# 16. Take a sentence and print it with a message before it
text = input('Enter the sentence: ')
print('You said:', text)


# 17. Take three values and print them in one line separated by space
a = int(input('Enter first value: '))
b = int(input('Enter second value: '))
c = int(input('Enter third value: '))
print(a, b, c)


# 18. Take a number and print its square in the given format
side = int(input('Enter the side: '))
print(f'Square is {side * side}')

#19. Find the length of a string
s = 'elephant'
print(len(s))


#20. Convert a string to uppercase
s = 'mining'
s = s.upper()
print(s)


#21. Replace a character in a string
s = 'network'
s = s.replace('n', 'o')
print(s)


#22. Capitalize the first character of a string
s = 'python'
s = s.capitalize()
print(s)


#23. Capitalize the first character of each word using title()
s = 'python'
s = s.title()
print(s)


#24. Count the occurrences of a character in a string
word = 'sessions'
word = word.count('s')
print(word)


#25. Remove extra whitespace from a string
s = 'programming '
s = s.strip()
print(s)


#26. Concatenate two strings
a = 'python'
b = 'programming'
c = a + ' ' + b
print(c)