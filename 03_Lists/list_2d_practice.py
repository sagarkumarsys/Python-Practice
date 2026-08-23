# 1. Print all elements of a 2D list
li = [[1, 2, 3], [3, 4, 5]]

for row in li:
    for num in row:
        print(num)


# 2. Print the second element of each list
li = [[1, 2, 3], [3, 4, 5]]

for i in range(len(li)):
    print(li[i][1])


# 3. Print all elements using nested loops
li = [[1, 2, 3], [3, 4, 5]]

for i in range(len(li)):
    for j in range(len(li[i])):
        print(li[i][j])


# 4. Find the sum of all elements in a 2D list
li = [[1, 2, 3], [3, 4, 5]]
total = 0

for i in range(len(li)):
    for j in range(len(li[i])):
        total += li[i][j]

print(total)


# 5. Print elements row by row
li = [[1, 2, 3], [4, 5, 6]]

for i in range(len(li)):
    for j in range(len(li[i])):
        print(li[i][j])


# 6. Print elements column by column
li = [[1, 3, 5], [7, 9, 8]]

for j in range(len(li[0])):
    for i in range(len(li)):
        print(li[i][j])


# 7. Find the maximum element in a 2D list
li = [[1, 3, 5], [7, 9, 8]]

maximum = li[0][0]

for i in range(len(li)):
    for j in range(len(li[i])):
        if li[i][j] > maximum:
            maximum = li[i][j]

print("Maximum element is", maximum)


# 8. Find the maximum element in a list
li = [1, 3, 5, 9]
maximum = li[0]

for i in range(len(li)):
    if li[i] > maximum:
        maximum = li[i]

print(maximum)


# 9. Find the minimum element in a 2D list
li = [[2, 4], [2, 2, 6]]

minimum = li[0][0]

for i in range(len(li)):
    for j in range(len(li[i])):
        if li[i][j] < minimum:
            minimum = li[i][j]

print("Minimum element is", minimum)


# 10. Count the total number of elements
li = [[2, 4], [2, 2, 6]]
count = 0

for i in range(len(li)):
    for j in range(len(li[i])):
        count += 1

print(count)


# 11. Print each row of a 2D list separately
li = [[2, 4], [2, 2, 6]]

for i in range(len(li)):
    print(li[i])


# 12. Find the sum of elements in each row
li = [[1, 2, 5], [2, 2, 1]]

for i in range(len(li)):
    total = 0

    for j in range(len(li[i])):
        total += li[i][j]

    print(total)


# 13. Find the sum of elements in each column
li = [[1, 2, 3], [2, 1, 3]]

for j in range(len(li[0])):
    total = 0

    for i in range(len(li)):
        total += li[i][j]

    print(total)


# 14. Print the main diagonal elements
li = [[1, 2, 4], [2, 5, 1]]

for i in range(len(li)):
    for j in range(len(li[i])):
        if i == j:
            print(li[i][j])


# 15. Print the secondary diagonal elements
li = [[1, 2, 4], [2, 5, 1]]

for j in range(len(li[0])):
    for i in range(len(li)):
        if i + j == len(li) - 1:
            print(li[i][j])


# 16. Find the sum of diagonal elements
li = [[1, 2, 4], [2, 5, 1]]
total = 0

for i in range(len(li)):
    for j in range(len(li[i])):
        if i == j:
            total += li[i][j]

print(total)


# 17. Count the even numbers in a 2D list
li = [[2, 2, 1], [1, 4, 2]]
count = 0

for i in range(len(li)):
    for j in range(len(li[i])):
        if li[i][j] % 2 == 0:
            count += 1

print(count)


# 18. Count the odd numbers in a 2D list
li = [[1, 2, 3], [3, 1, 2]]
count = 0

for i in range(len(li)):
    for j in range(len(li[i])):
        if li[i][j] % 2 != 0:
            count += 1

print(count)


# 19. Replace all negative values with 0
li = [[-1, 2, 3], [-3, 1, 2]]

for i in range(len(li)):
    for j in range(len(li[i])):
        if li[i][j] < 0:
            li[i][j] = 0

print(li)


# 20. Find the position of a given element
li = [[1, 2, 3], [3, 1, 2]]
x = 3

for i in range(len(li)):
    for j in range(len(li[i])):
        if li[i][j] == x:
            print("Row", i, "Column", j)


# 21. Check whether an element exists in a 2D list
li = [[1, 2, 4], [2, 2, 3]]
n = int(input("Enter the number: "))

is_found = False

for i in range(len(li)):
    for j in range(len(li[i])):
        if li[i][j] == n:
            is_found = True

if is_found:
    print("Element exists in the 2D list")
else:
    print("Element does not exist in the 2D list")


# 22. Flatten a 2D list into a single list
li = [[1, 2, 4], [2, 2, 3]]
new_li = []

for i in range(len(li)):
    for j in range(len(li[i])):
        new_li.append(li[i][j])

print(new_li)