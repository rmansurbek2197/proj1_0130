# 1.1
numbers = [10, 20, 30, 40, 50]
print(len(numbers))
print(numbers[2])
print(30 in numbers)
print(numbers[-2:])
print(sum(numbers))

# 1.2
fruits = ['apple', 'banana', 'cherry']
fruits.append('kiwi')
fruits.remove('banana')
fruits.insert(fruits.index('cherry'), 'peach')
fruits.sort()
print(fruits)

# 1.3
scores = [85, 90, 78, 92, 88]
total = sum(scores)
avg = total / len(scores)
above_avg = [x for x in scores if x > avg]
print(total)
print(avg)
print(list(reversed(above_avg)))

# 1.4
items = [1, 2, 2, 3, 3, 4, 1]
unique_items = sorted(list(set(items)))
print(unique_items[0], unique_items[-1])
print(len(unique_items))
print(unique_items)

# 1.5
list1 = [1, 3, 5]
list2 = [2, 4, 6]
merged = sorted(list1 + list2)
evens = [x for x in merged if x % 2 == 0]
print(sum(evens))
