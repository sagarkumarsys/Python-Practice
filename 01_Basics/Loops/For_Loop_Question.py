# Print numbers from 1 to 9
for i in range(1, 10):
    print(i)


# Print numbers from 10 to 1
for i in range(10, 0, -1):
    print(i)


# Print even numbers from 1 to 50
for i in range(1, 51):
    if i % 2 == 0:
        print(i)


# Print odd numbers from 1 to 50
for i in range(1, 51):
    if i % 2 != 0:
        print(i)


# Print multiples of 10 from 0 to 100
for i in range(0, 101, 10):
    print(i)


# Print multiples of 5 from 5 to 50
for i in range(5, 51, 5):
    print(i)


# Print numbers from 100 to 0 with a step of 5
for i in range(100, 0, -5):
    print(i)


# Print squares of numbers from 1 to 10
for i in range(1, 11):
    print(i * i)


# Print cubes of numbers from 1 to 5
for i in range(1, 6):
    print(i * i * i)


# Find sum of numbers from 1 to 100
sum = 0
for i in range(1, 101):
    sum += i

print(sum)


# Find sum of even numbers from 1 to 50
sum = 0
for i in range(1, 51):
    if i % 2 == 0:
        sum += i

print(sum)


# Add even numbers from 1 to 50
sum = 0
for i in range(1, 51):
    if i % 2 == 0:
        sum += i


# Print table of 7
for i in range(1, 11):
    print(i * 7)


# Print numbers divisible by 4
for i in range(1, 101):
    if i % 4 == 0:
        print(i)


# Skip multiples of 3
for i in range(1, 31):
    if i % 3 == 0:
        continue
    print(i)


# Stop when the number reaches 25
for i in range(1, 50):
    if i == 25:
        break
    print(i)


# Print numbers from 20 to 1
for i in range(20, 0, -1):
    print(i)


# Print multiples of 6 from 1 to 100
for i in range(1, 101):
    if i % 6 == 0:
        print(i)


# Print even numbers from 2 to 20
for i in range(2, 21, 2):
    print(i)


# Print numbers from 100 to 1 in reverse order
for i in range(100, 0, -1):
    print(i)


# Count numbers from 1 to 100
count = 0
for i in range(1, 101):
    count += 1

print(count)