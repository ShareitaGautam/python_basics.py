if __name__ == '__main__':
    # This block runs ONLY when you run this file directly (not when imported)

    print('Bootcamp')  # prints a simple message
    print('Hello World')  # prints another message

    # ------------------- LIST BASICS -------------------
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  # create a list of numbers from 1 to 10

    print(numbers[-2])  # negative index: -1 is last element (10), -2 is second last (9)

    # ------------------- SLICING (SUBLIST) -------------------
    # slicing format: numbers[start : end]
    # start is INCLUDED, end is EXCLUDED
    # here: -4 means 4th element from the end, -1 means last element (but excluded)
    print(numbers[-4:-1])  # prints [7, 8, 9]

    # ------------------- ADDING AND UPDATING LIST -------------------
    numbers.append(11)  # append adds an element at the end of the list
    print(numbers)  # now list becomes [1..10, 11]

    numbers[9] = 100  # update by index: index 9 was 10, now it becomes 100
    print(numbers)  # list now has 100 instead of 10

    x = numbers[0]  # store the first element (index 0) into variable x
    print(x)  # prints 1

    # ------------------- LOOP THROUGH LIST -------------------
    # for-loop reads the list left to right and gives each element one by one
    for num in numbers:
        print(num)  # prints each element on a new line

    # ------------------- IF / ELIF / ELSE -------------------
    a = 50
    b = 50

    # compare a and b and print which condition is true
    if a > b:
        print("a>b")
    elif a < b:
        print("a<b")
    else:
        print("a==b")  # runs when both above conditions are false (means a == b)

    # ------------------- EVEN / ODD CHECK -------------------
    # % is modulus operator (remainder)
    # if a % 2 == 0, it means a is divisible by 2 => even
    if a % 2 == 0:
        print("a is even")
    else:
        print("a is odd")

    # ------------------- EMPTY LIST + APPEND -------------------
    names = []  # create an empty list
    print(names)  # prints []

    names.append("john")  # add one string to the list
    print(names)  # prints ['john']

    # ------------------- CREATE EVEN-NUMBERS LIST -------------------
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  # reset numbers list
    even = []  # empty list to store even numbers

    # iterate through numbers
    for num in numbers:
        # check if the number is even
        if num % 2 == 0:
            # collect: add even number into even list
            even.append(num)

    print(even)  # prints [2, 4, 6, 8, 10]

    # ------------------- ITERATE WITH INDEX (range) -------------------
    # range(start, stop, step)
    # start = 0
    # stop = len(numbers) (not included)
    # step = 3 means jump by 3 positions each time
    #upper end is length of numbers
    for i in range(0, len(numbers), 3):
        print(numbers[i])  # prints elements at index 0, 3, 6, 9

    # ------------------- FIND MINIMUM NUMBER IN LIST -------------------
    numbers = [10, 2, 3, 4, 5, 8, 7, 6, 9, 1]  # new list
    min = numbers[0]  # assume first element is the smallest initially

    # check every number and update min when a smaller number is found
    for num in numbers:
        if num < min:
            min = num

    print(min)  # prints the smallest value (1)

    # ------------------- DICTIONARY (KEY-VALUE PAIRS) -------------------
    # dictionary stores values using unique keys (like HashMap)
    d = {}
    d["a"] = 5  # key "a" has value 5
    d["b"] = 6  # key "b" has value 6
    print(d)  # prints dictionary

    # update: fetch current value of "a" and add 1
    d["a"] = d["a"] + 1
    print(d)  # now "a" becomes 6 and replace the current value of a to 6

    d["c"] = 10  # create key "c"
    d["c"] = 11  # overwrite value of "c" (10 replaced by 11)
    print(d)

    # ------------------- CHECK IF A KEY EXISTS we use in operator -------------------
    x = "e" # define a variable
    if x in d:  # checks whether key "e" exists
        print(d[x])  # if exists, print its value
    else:
        print("key does not exist in dictionary")

    # check for key "a"
    if "a" in d:
        print(d["a"])  # prints value of "a"
    else:
        print("key does not exist in a dictionary")

    # ------------------- COUNT OCCURRENCES OF A TARGET -------------------
    numbers = [10, 2, 3, 4, 5, 8, 7, 6, 9, 1, 10, 3, 2, 1, 2]
    target = 1  # we want to count how many times 1 appears
    count = 0  #counter

    for num in numbers:
        if num == target:  # if current element matches target
            count += 1  # increase count by 1

    print(count)  # prints total occurrences of target (1)

    # ------------------- COUNT OCCURRENCES OF ALL NUMBERS (FREQUENCY MAP) -------------------
    numbers = [1, 2, 2, 3]
    d = {}  # dictionary to store: number -> count

    for num in numbers:
        if num in d:  # if number already seen, increase its count
            d[num] = d[num] + 1
        else:  # first time seeing this number, start count at 1
            d[num] = 1

    print(d)  # prints frequency dictionary (example: {1:1, 2:2, 3:1}), entry in a dictionary
