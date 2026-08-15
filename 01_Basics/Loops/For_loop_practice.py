# Print numbers from 43 to 100 with a step of 3
for i in range(43, 101, 3):
    print(i)


# Print numbers from 99 to 1 and check even or odd
for i in range(99, 0, -1):
    if i % 2 == 0:
        print('Even', i)
    else:
        print('Odd', i)


# Print even numbers from 1 to 100
for i in range(1, 101):
    if i % 2 == 0:
        print(i)


# Find product of numbers from 1 to 4
prod = 1
for i in range(1, 5):
    prod *= i

print(prod)


# Find sum of even numbers from 2 to 100
sum = 0
for i in range(2, 101):
    if i % 2 == 0:
        sum += i

print(sum)


# Find sum of odd numbers from 1 to 100
sum = 0
for i in range(1, 101, 2):
    sum += i

print(sum)


# Find product of numbers from 40 to 36
prod = 1
for i in range(40, 35, -2):
    prod *= i

print(prod)


# Count the number of factors
n = 17
factor = 0

for i in range(1, n + 1):
    if n % i == 0:
        factor += 1

print(factor)


# Find factorial of a number
n = 5
factor = 1

for i in range(1, n + 1):
    factor *= i

print(factor)


# Print each character of a string
st = 'Rahul'
for i in range(0, len(st)):
    print(st[i])


# Print string characters in reverse order
st = 'Rahul'
for i in range(len(st) - 1, -1, -1):
    print(st[i])


# Print characters at odd indexes
st = 'Rahul'
for i in range(1, len(st), 2):
    print(st[i])


# Print every third character starting from index 2
st = 'abcdefghijklmnop'
for i in range(2, len(st), 3):
    print(st[i])


# Skip numbers divisible by 3
for i in range(1, 11):
    if i % 3 == 0:
        continue
    print(i)


# Skip even numbers from 20 to 200
for i in range(20, 201):
    if i % 2 == 0:
        continue
    print(i)


# Skip numbers from 15 to 20
for i in range(1, 40):
    if 15 <= i <= 20:
        continue
    print(i)


# Skip numbers divisible by both 2 and 3
for i in range(1, 21):
    if i % 2 == 0 and i % 3 == 0:
        continue
    print(i)


# Stop when a number is divisible by both 3 and 5
for i in range(1, 101):
    if i % 3 == 0:
        if i % 5 == 0:
            break
    print(i)


# Skip numbers ending with 6
for i in range(1, 101):
    if i % 10 == 6:
        continue
    print(i)


# Count occurrences of a number in a list
li = [1, 2, 3, 4, 1]
count = 0

for num in li:
    if num == 2:
        count = count + 1

print(count)


# Reverse a list using a for loop
li = [1, 2, 3, 4, 1]
reverse = []

for num in range(len(li) - 1, -1, -1):
    reverse.append(li[num])

print(reverse)


