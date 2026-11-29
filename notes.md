### TIER 0: The True Python Fundamentals

## Lesson0.1: Memory, References, and Mutability
- Immutable (cannot be changed in place): int, float, str, tuple, bool
- Mutable (can be changed in place): list, dict, set
- let a= [1, 2, 3, 4] then b = a does not copy the list. It just creates a new label(b) pointing to the exact same object in memory.
- If you mutate b, you mutate a
- To copy a list use b= a.copy()
-  
# Why this matter?
- If you pass a list into a function and modify it, the original list changes.
- But if you pass a string or an integer, it does NOT change the original, because strings and integers are immutable.
# DRILL
def mystery(x, arr):
    x = x + 5
    arr.append(10)
    return x

num = 10
my_list = [1, 2]

result = mystery(num, my_list)

print(num)        # 1. What prints here?
print(my_list)    # 2. What prints here?
print(result)     # 3. What prints here?

- predict the answer for this code

-answer: 1. print(num) outputs 10

Reason: Integers in Python are immutable. When num is passed into the function as x, the line x = x + 5 does not change the original num. Instead, it creates a new integer object (15) bound to the local variable x. The original num in the outer scope remains untouched.

2. print(my_list) outputs [1, 2, 10]

Reason: Lists in Python are mutable and are passed into functions by reference. The parameter arr points to the exact same list in memory as my_list. Therefore, calling arr.append(10) modifies the original list directly.

3. print(result) outputs 15

Reason: The function mystery() explicitly returns the value of the local variable x (which is 15 after the math operation). The outer variable result captures this return value.


## Lesson 0.2: Strings, Slicing, and the deque (Queue)
- Strings are just a list of characters,but they are immutable.
- you cannot do s[0] = 'a'. You have to create a new string

1. The Slice Syntax: s[start : stop : step]
s[start:stop] goes from start up to stop -1
s[::-1] reverses the string/list
s[:k] gets the first k elements
s[k:] gets everything from index k to end

- Slicing creates a new list/string in memory.
for example: in merge sort we do, left = a[:mid] inside a loop, you are using O(n) space everytime.

2. String Manipulation
- "abc" + "def" works, but it creates a new string every time. If you do this in a loop, it's slow
- Instead, use a list and "".join()

s = "".join(["a", "b", "c"])  is better than   s = ""
                                               for char in ["a", "b", "c"]:
                                                   s += char

TC: O(n)                                         TC: O(n^2)

3. Queues (FIFO) and deque
- you might think a queue is just a list where you add to the end and remove from the front (append() and pop(0))
- pop(0) is O(n) because Python has to shift every other element in this list to the left
- Instead use collections.deque (double-ended queue). It is optimized for adding and removing from both ends in O(1) time.

## Lesson 0.3: Dicts, Sets, and Frequency Counting
1. Sets (The Hash Set)
- A set is a collection of unique items. There are no duplicates. Looking up an item takes O(1) time (instantly, no matter how big the set is).

2. Dicts (The Hash Map)
- A dict stores Key: value pairs. Again, lookups are O(1)

3. frequency counting
- If you have list of items and you need to count how many times each appears, here is the manual way:
arr = ["a", "b", "a", "c", "a"]
counts = {}
for item in arr:
    if item in counts:
        counts[item] += 1
    else:
        counts[item] = 1
#counts is now {'a': 3, 'b': 1, 'c': 1}


### TIER 1: Basic Algorithms & Math

1. Modulo(%) and Integer Division(//)
- a % b gives the remainder. (e.g., 7 % 3 is 1). Use this to ckeck if a number is even (x % 2 == 0).
- a // b gives the floor division(drops the decimal). (e.g., 7 // 3 = 2). You need this in Binary Search and Merge Sort.

2. GCD (Greatest Common Divisor)
- The biggest number that divides both a and b evenly.
- Euclidean algorithm: GCD(a,b) = GCD(b, a % b).Keep goining until b == 0.
def gcd(a,b):
    while b:
        a, b = b, a % b
    return a
- python has a buitl-in match.gcd(a, b). 
- math.gcd() uses the Euclidean algorithm under the hood in CPython (Python's standard implementation)

3. Prime Numbers
- A prime is only divisible by 1 and itself

def is_Prime(n):
    if n<=1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
        return False
    return True

- int(n**0.5) + 1 because, factors come in pairs. If n is divisible by 2 then n is also divisible by n/2. 
- You only need to check up to the sqaure root of n.
- This makes it much faster

4. Bit Manipulation(The Trick Questions)
- Computers store numbers in binary (0s and 1s).
- Bitwise operators let you manipulate them directly.
- Interviewers use these for "clever" O(1) solutions.

i. & (AND): Both must be 1. (5 & 3 is 1)
ii. | (OR): At least one must be 1. (5 | 3 is 7)
iii. ^ (XOR): only one must be 1. (5 ^ 3 is 6)
     crucuial trick: x ^ x = 0 and x ^ 0 = x
iv. << (Left Shift): x << 1 multiplies by 2
v. >> (Right Shift): x >> 1 divides by 2 (integer division)

- Check if number is even or odd without %

if x & 1 == 1:
    print("odd)
else:
    print("Even)

# DRILL
Write a function is_power_of_two(n) that returns True if a number is a power of 2, and False otherwise. (e.g., 1, 2, 4, 8, 16 should return True; 3, 5, 6 should return False).


### TIER 2: searching and sorting techniques




### TIER 3: Core Problem-Solving Patterns

# 1. Two Pointers
- concept: use two indices (left and right) to traverse the data, avoiding nested loops (e.g. is_palindrome, Two Sum II)
- Opposite Ends: Pointers start at the ends and move toward each other.

- Fast & Slow(Tortoise & Hare): Both start at the beginning; one move twice as fast.uses:
    a.Finding the Middle of a Linked List: When fast reaches the end, slow is exactly in the middle.
    b.Detecting a Cycle (Loop): If the list has a loop, the fast pointer will eventually lap the slow pointer, and they will meet at the exact same node.(ex:Floyd's cycle detection)

- Same direction: Both start at the beginning, one reads, one writes (e.g., Remove Duplicates from Sorted Array)

# 2. Sliding Window
- concept: A specialized version of Two pointers where you maintain a "window" (a subarray or substring) and slide it across the data. It turns O(n^2) nested loops into O(n) time.
- Fixed Window: The windo size k is constant (e.g., Max sum of 3 consecutive numbers)
- Variable Window: The window grows and shrinks based on a condition. (e.g., Longest Substring Without Repeating Characters).

# 3. Hashing & Frequency Counting
- concept: Use dict and set to trade memory for speed. This turns O(n^2) lookups into O(1)
- Seen set: Store what you've seen to find duplicates or complements. (e.g., Two sum unsorted, Contains Duplicate).
- Frequency Map: Count occurences. (e.g., Valid Anagram, Grooup Anagrams).
- Prefix/Suffix Maps: Store data from left to right, then right to left.(e.g., Product of Array Except self).


# 4. Prefix Sums
- concept: Pre-calculate the cumulative sum of an array so you can answer "What is the sum of this subarray?" in O(1) time.
- Basic Prefix Sum: prefix[i]= prefix[i-1] + arr[i]
- Subarray Sum Equals K: combine prefic sums with a Hash Map to find the target sums.

# 5. Kadane's Algorithm
- concept: A specific, greedy dynamic programming pattern used for finding the Maximum Subarray Sum
- logic: Keep a running sum. If the running sum drops below 0, reset it to 0. Track maximum sum seen so far. (O(n) time)





