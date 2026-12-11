# GoMyCode - Python Data Structures
# Questions 1 to 6

# Question 1: Multiply all items in a list
my_list = [2, 3, 6]
result = 1

for x in my_list:
    result *= x

print("Question 1:", result)


# Question 2: Sort tuples by their last element (in increasing order)
my_list = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
my_list.sort(key=lambda x: x[-1])
print("Question 2:", my_list)


# Question 3: Combine dictionaries by adding values for common keys
d1 = {'a': 100, 'b': 200, 'c': 300}
d2 = {'a': 300, 'b': 200, 'd': 400}

result = d2.copy()
for key, value in d1.items():
    if key in result:
        result[key] += value
    else:
        result[key] = value

print("Question 3:", result)


# Question 4: Generate a dictionary of squares from 1 to n
n = int(input("Question 4 - Enter a number: "))
squares = {}

for i in range(1, n + 1):
    squares[i] = i * i

print("Question 4:", squares)


# Question 5: Sort tuples by their float element (descending order)
my_list = [
    ('item1', '12.20'),
    ('item2', '15.10'),
    ('item3', '24.5')
]
my_list.sort(key=lambda x: float(x[1]), reverse=True)
print("Question 5:", my_list)


# Question 6: Create, iterate over, add to, and remove from a set
my_set = {0, 1, 2, 3, 4}
print("Question 6 - Initial set:", my_set)

print("Question 6 - Iterating over the set:")
for item in my_set:
    print(item)

my_set.add(5)
print("Question 6 - After adding 5:", my_set)

my_set.remove(2)
print("Question 6 - After removing 2:", my_set)
