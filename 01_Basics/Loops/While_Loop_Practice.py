# Print numbers from 0 to 4
i = 0
while i < 5:
    print(i)
    i += 1


# Print numbers from 5 to 1
i = 5
while i > 0:
    print(i)
    i = i - 1


# Print numbers from 1 to 20 and stop
i = 1
while i < 101:
    print(i)
    if i == 20:
        break
    i = i + 1


# Print numbers from 100 to 75 and stop
i = 100
while i > 1:
    print(i)
    if i == 75:
        break
    i = i - 1


# Print odd numbers from 1 to 100
i = 1
while i < 101:
    if i % 2 == 0:
        i = i + 1
        continue
    print(i)
    i = i + 1


# Skip number 10
i = 1
while i < 101:
    if i == 10:
        i += 1
        continue
    print(i)
    i = i + 1


# Skip multiples of 7 from 20 to 60
i = 20
while i < 61:
    if i % 7 == 0:
        i = i + 1
        continue
    print(i)
    i = i + 1


# Count even numbers from 1 to 30
i = 1
count = 0

while i < 31:
    if i % 2 == 0:
        count += 1
    i += 1

print(count)


# Find sum of even numbers from 1 to 30
i = 1
total = 0

while i <= 30:
    if i % 2 == 0:
        total = total + i
    i += 1

print(total)


# Find product of odd numbers from 20 to 35
i = 20
prod = 1

while i < 36:
    if i % 2 != 0:
        prod = prod * i
    i = i + 1

print(prod)


# Find sum of digits of a number
n = 1234
sum = 0

while n != 0:
    digit = n % 10
    sum = sum + digit
    n = n // 10

print(sum)


# Find product of digits of a number
n = 1234
prod = 1

while n != 0:
    digit = n % 10
    prod = prod * digit
    n = n // 10

print(prod)


# Print numbers from 5 to 1
i = 5

while i > 0:
    print(i)
    i = i - 1