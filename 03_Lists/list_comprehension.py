# 1. Generate a list of odd numbers from 1 to 100

li = [x for x in range(1, 101) if x % 2 != 0]

print(li)


# 2. Generate the squares of numbers from 1 to 10

li = [x * x for x in range(1, 11)]

print(li)


# 3. Generate a list of words with length less than 4

li = ['apple', 'car', 'elephant', 'dog', 'cat']

li = [x for x in li if len(x) < 4]

print(li)


# 4. Generate a list of numbers greater than 10

li = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 17]

li = [x for x in li if x > 10]

print(li)


# 5. Generate a list of odd numbers from 100 to 1

li = [x for x in range(100, 0, -1) if x % 2 != 0]

print(li)


# 6. Create a shallow copy of a nested list

import copy

li = [[2, 3, 4], [3, 4, 5], 1, 2]

new_li = copy.copy(li)

new_li[0][0] = 0

print(li)
print(new_li)


# 7. Create a deep copy of a nested list

import copy

li = [[2, 3, 4], [3, 4, 5], 1, 2]

new_li = copy.deepcopy(li)

new_li[0][0] = -1

print(li)
print(new_li)
