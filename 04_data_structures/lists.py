# ==========================================
# LISTS + LIST METHODS + SLICING
# ==========================================
# A list is like a JavaScript Array. It keeps many values in order,
# and you can change them.


# ---------- 1. Create and read ----------
fruits = ["Apple", "Mango", "Banana"]
print(fruits[0])    # Apple
print(fruits[-1])   # Banana -> the last one
print(len(fruits))  # 3


# ---------- 2. Change an item ----------
fruits[1] = "Orange"
print(fruits)  # ['Apple', 'Orange', 'Banana']


# ---------- 3. Add items ----------
fruits.append("Grapes")     # add at the end (JavaScript: push)
fruits.insert(0, "Kiwi")    # add at any position: insert(index, value)
print(fruits)  # ['Kiwi', 'Apple', 'Orange', 'Banana', 'Grapes']

fruits.extend(["Papaya", "Lemon"])  # add a whole list
print(len(fruits))  # 7


# ---------- 4. Remove items ----------
fruits.remove("Kiwi")  # remove by value
last = fruits.pop()    # remove the last item and get it back
print(last)            # Lemon
del fruits[0]          # remove by index
print(fruits)          # ['Orange', 'Banana', 'Grapes', 'Papaya']


# ---------- 5. Sort, reverse, count ----------
numbers = [5, 2, 9, 2]
numbers.sort()
print(numbers)  # [2, 2, 5, 9]
numbers.sort(reverse=True)
print(numbers)  # [9, 5, 2, 2]
numbers.reverse()
print(numbers)           # [2, 2, 5, 9]
print(numbers.count(2))  # 2 -> how many times 2 appears
print(numbers.index(5))  # 2 -> the position of 5
print(sum(numbers), min(numbers), max(numbers))  # 18 2 9


# ---------- 6. Slicing [start:stop:step] ----------
# The stop position is not included. You get a new list.
nums = [10, 20, 30, 40, 50]
print(nums[1:4])   # [20, 30, 40]
print(nums[:2])    # [10, 20]          -> first 2
print(nums[-2:])   # [40, 50]          -> last 2
print(nums[::2])   # [10, 30, 50]      -> every second item
print(nums[::-1])  # [50, 40, 30, 20, 10] -> reversed


# ---------- 7. The copy trap ----------
a = [1, 2]
b = a          # NOT a copy, both names point to the same list
b.append(3)
print(a)       # [1, 2, 3] -> a changed too!

c = a.copy()   # this is a real copy
c.append(4)
print(a)       # [1, 2, 3] -> a is safe


# ---------- REMEMBER ----------
# Do not write numbers = numbers.sort(). sort() returns None, so you lose your list.
# Write only numbers.sort(), or use sorted(numbers) to get a new list.


# ---------- PRACTICE ----------
# 1. Make a list of 5 friends. Add one, remove one, then sort the list.
# 2. Find the biggest number in [4, 9, 1, 7] with a loop, without using max().
