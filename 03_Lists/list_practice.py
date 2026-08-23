# 1. Print an element at a specific index
li = [1, 2, 3, 4, 5]
print(li[2])


# 2. Add an element to the list using append()
li = [1, 2, 3, 4, 5]
li.append(6)
print(li)


# 3. Add multiple elements using extend()
li = [1, 2, 3, 4, 5, 6]
li1 = [7, 8, 9, 10]
li.extend(li1)
print(li)


# 4. Find the largest element using for loop
li = [1, 2, 3, 4, 5, 7, 8]
largest = li[0]

for i in range(len(li)):
    if li[i] > largest:
        largest = li[i]

print("Largest number is", largest)


# 5. Find the largest element using while loop
li = [1, 2, 3, 4, 5, 6]
i = 0
largest = li[0]

while i < len(li):
    if li[i] > largest:
        largest = li[i]
    i += 1

print(largest)


# 6. Find the sum of odd and even numbers
li = [1, 2, 3, 4, 5, 6, 7]
odd = 0
even = 0

for num in li:
    if num % 2 == 0:
        even += num
    else:
        odd += num

print("Even sum:", even)
print("Odd sum:", odd)


# 7. Separate even and odd numbers
li = [1, 2, 3, 4, 5, 6, 7]

even = []
odd = []

for num in li:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

print("Even numbers:", even)
print("Odd numbers:", odd)


# 8. Find the product of all elements
li = [1, 2, 3, 4]
prod = 1

for num in li:
    prod *= num

print(prod)


# 9. Insert an element at a specific position
li = [1, 2, 3, 4, 5]
li.insert(0, 6)
print(li)


# 10. Print all elements of the list
li = [1, 2, 3, 4, 5, 6]

for num in li:
    print(num)


# 11. Print palindrome numbers from 100 to 200
for num in range(100, 201):
    reverse = 0
    n = num

    while n > 0:
        digit = n % 10
        n = n // 10
        reverse = reverse * 10 + digit

    if reverse == num:
        print(num)


# 12. Print prime numbers from 100 to 2
for num in range(100, 1, -1):
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count += 1

    if count == 2:
        print(num)


# 13. Find maximum and minimum values
li = [1, 2, 3, 4, 5]
largest = li[0]
smallest = li[0]

for ele in li:
    if ele > largest:
        largest = ele

    if ele < smallest:
        smallest = ele

print("Largest:", largest)
print("Smallest:", smallest)


# 14. Count occurrences of an element
li = [1, 2, 4, 5, 8, 2]

count = 0

for ele in li:
    if ele == 2:
        count += 1

print(count)


# 15. Find the product of odd elements
li = [1, 2, 4, 5, 8, 2, 5]
prod = 1

for num in li:
    if num % 2 != 0:
        prod *= num

print(prod)


# 16. Reverse a list using a loop
li = [1, 2, 4, 5, 8, 2, 5]
new_list = []

for i in range(len(li) - 1, -1, -1):
    new_list.append(li[i])

print(new_list)


# 17. Reverse a list using reverse()
li = [1, 2, 4, 5, 8, 2, 5]
li.reverse()

print(li)


# 18. Reverse a list using slicing
li = [1, 2, 4, 5, 8, 2, 5]
new_list = li[::-1]

print(new_list)


# 19. Reverse a list using swapping
li = [1, 2, 4, 5, 8, 2, 5]

left = 0
right = len(li) - 1

while left < right:
    li[left], li[right] = li[right], li[left]
    left += 1
    right -= 1

print(li)


# 20. Find the product of array elements except self
li = [1, 2, 3, 4]
prod = 1

for num in li:
    prod *= num

new_li = []

for num in li:
    new_li.append(prod // num)

print(new_li)


# 21. Count total even numbers
li = [1, 2, 3, 4, 5, 6]
count = 0

for num in li:
    if num % 2 == 0:
        count += 1

print("Total even numbers:", count)


# 22. Find common elements in two lists
li1 = [1, 2, 3, 4, 5]
li2 = [3, 4, 5, 6, 7]

common = []

for num in li1:
    if num in li2:
        common.append(num)

print(common)


# 23. Remove duplicate elements using set
li = [1, 2, 1, 2, 3, 4]

s = set(li)

print(s)


# 24. Remove duplicate elements using loop
li = [1, 2, 1, 2, 3, 4]
unique = []

for ele in li:
    if ele not in unique:
        unique.append(ele)

print(unique)


# 25. Find the second largest element
li = [1, 2, 3, 4, 5]

largest = li[0]
second_largest = li[0]

for ele in li:
    if ele > largest:
        largest = ele

for ele in li:
    if ele < largest and ele > second_largest:
        second_largest = ele

print("Second largest:", second_largest)


# 26. Find the second largest using sorting
li = [1, 2, 3, 4, 7, 3, 8]

li.sort()

print(li[-2])


# 27. Find the third largest element
li = [1, 2, 3, 4, 5]

largest = li[0]
second_largest = li[0]
third_largest = li[0]

for ele in li:
    if ele > largest:
        largest = ele

for ele in li:
    if ele < largest and ele > second_largest:
        second_largest = ele

for ele in li:
    if ele > third_largest and ele < second_largest:
        third_largest = ele

print("Third largest element is", third_largest)


# 28. Find the third largest using sorting
li = [1, 3, 4, 2, 5, 9, 8]

li.sort()

print(li[-3])


# 29. Reverse each word in a sentence
li = ["This is is a sentence"]

words = li[0].split()
reversed_words = []

for word in words:
    reversed_words.append(word[::-1])

result = " ".join(reversed_words)

print(result)


# 30. Print only positive numbers
nums = [3, -1, 5, -7, 8, -2]
positive = []

for ele in nums:
    if ele > 0:
        positive.append(ele)

print(positive)


# 31. Check whether a number is palindrome
n = 12321
original = n
reverse = 0

while n > 0:
    digit = n % 10
    n = n // 10
    reverse = reverse * 10 + digit

if reverse == original:
    print("Palindrome")
else:
    print("Not Palindrome")


# 32. Check whether a list is palindrome
nums = [1, 2, 3, 2, 1]

if nums == nums[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")


# 33. Find indexes of two numbers whose sum equals target
li = [1, 2, 3, 4, 5]
target = 7

for i in range(len(li)):
    for j in range(i + 1, len(li)):
        if li[i] + li[j] == target:
            print(i, j)


# 34. Find the product of all positive numbers
li = [1, -2, 3, -4, 5]

prod = 1

for ele in li:
    if ele > 0:
        prod *= ele

print(prod)


# 35. Print all even numbers
li = [1, 2, 3, 4, 5, 6]

for num in li:
    if num % 2 == 0:
        print(num)