# ==========================================
# STRINGS (text)
# ==========================================


# ---------- 1. Create a string ----------
single = 'Hello'
double = "It's me"  # if the text contains ', use " outside
multi = """Line 1
Line 2"""
print(single, double)  # Hello It's me
print(multi)


# ---------- 2. Index = the position of each letter ----------
#  P  y  t  h  o  n
#  0  1  2  3  4  5
# -6 -5 -4 -3 -2 -1
word = "Python"
print(word[0])    # P -> first letter (counting starts from 0)
print(word[-1])   # n -> last letter
print(len(word))  # 6 -> JavaScript: word.length


# ---------- 3. Slicing = take a part [start:stop] ----------
# The stop position is not included
print(word[0:3])   # Pyt
print(word[:3])    # Pyt    -> from the beginning
print(word[3:])    # hon    -> to the end
print(word[::-1])  # nohtyP -> reversed


# ---------- 4. Useful methods ----------
text = "  Hello World  "
print(text.strip())                       # Hello World -> removes spaces from both ends
print("hello".upper())                    # HELLO
print("HELLO".lower())                    # hello
print("umar khan".title())                # Umar Khan
print("I like tea".replace("tea", "coffee"))  # I like coffee
print("banana".count("a"))                # 3
print("hello".find("l"))                  # 2  -> first position of "l" (-1 if not found)
print("photo.png".endswith(".png"))       # True
print("123".isdigit())                    # True -> does it have only digits?


# ---------- 5. split and join ----------
words = "red,green,blue".split(",")
print(words)             # ['red', 'green', 'blue']
print("-".join(words))   # red-green-blue
# Careful: JavaScript uses words.join("-"), Python uses "-".join(words)


# ---------- 6. A string never changes ----------
name = "umar"
name.upper()         # this does not change name
print(name)          # umar
name = name.upper()  # you must store the result
print(name)          # UMAR


# ---------- PRACTICE ----------
# 1. Reverse "madam" and check if it stays the same (a palindrome).
# 2. How many words are in "I love Python"? (Hint: split and len)
