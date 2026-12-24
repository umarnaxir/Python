# ==========================================
# WHILE LOOP
# ==========================================
# A while loop keeps running as long as its condition is true.
# for   -> you know how many times to repeat
# while -> you do not know how many times, you only know the condition


# ---------- 1. Basic ----------
count = 1
while count <= 3:
    print(count)
    count += 1  # if you forget this line, the loop never stops!
# 1
# 2
# 3


# ---------- 2. Real example: spend until the money runs out ----------
money = 100
days = 0
while money >= 30:
    money -= 30  # spend 30 every day
    days += 1
print(f"Lasted {days} days, {money} rupees left")  # Lasted 3 days, 10 rupees left


# ---------- 3. Add the digits of a number ----------
number = 123
digit_sum = 0
while number > 0:
    digit_sum += number % 10  # last digit: 3, then 2, then 1
    number //= 10             # remove the last digit: 12, then 1, then 0
print(digit_sum)  # 6


# ---------- 4. while True ----------
# This loop runs forever until 'break' stops it.
# Programs with a menu use it (see 08_projects).
tries = 0
while True:
    tries += 1
    if tries == 3:
        print("That was 3 tries, stop now")
        break


# ---------- REMEMBER ----------
# If your program is stuck in an endless loop, press Ctrl + C in the terminal.


# ---------- PRACTICE ----------
# 1. Count down from 10 to 1, then print "Go!".
# 2. Start with 1 and keep doubling it until it is more than 1000. (Answer: 1024)
