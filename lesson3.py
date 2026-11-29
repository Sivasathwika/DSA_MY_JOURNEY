#1. Two pointers (Opposite ends)
def is_palindrome(s: str) -> bool:
    s = s.lower()
    left = 0
    right = len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left+=1
        while left < right and not s[right].isalnum():
            right-=1

        if s[left] != s[right]:
            return False

        left += 1
        right -= 1
    return True

print("Is Plaindrome:", is_palindrome("liril"))
print("Is Palindrome:",is_palindrome("A man, a plan, a canal: Panama")) 
print("Is Palindrome:",is_palindrome("race a car")) 

#2. Two pointers (Fast and slow)(floyd's cycle detection) (Happy Number)
#Input: 19                                           Input: 2
#1² + 9² = 1 + 81 = 82                               2² = 4
#8² + 2² = 64 + 4 = 68                               4² = 16 
#6² + 8² = 36 + 64 = 100                             1² + 6² = 37 
#1² + 0² + 0² = 1. (Happy! Return True)              .. eventually loops back to 4. (Not happy, it's a cycle. Return False).
def is_happy(n: int) -> bool:
    def get_next(num):
        total = 0
        while num > 0:
            digit = num % 10
            total += digit * digit
            num = num // 10
        return total

    slow = n
    fast = get_next(n)

    while fast != 1 and slow != fast:
        slow = get_next(slow)
        fast = get_next(get_next(fast))

    return fast == 1

print("Is Happy:",is_happy(19))


#3. Two pointers (Same direction)
# remove duplicates
def remove_duplicates(nums):
    if not nums:
        return 0
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[write-1]:
            nums[write] = nums[read]
            write += 1
    return write
arr = [1, 1, 2, 2, 3]
k = remove_duplicates(arr)
print("removed duplicates:",k, arr[:k])

#4. Sliding Window (Fixed size)
def max_sum_subarray(a, k):
    window_sum = sum(a[:k])
    max_sum = window_sum
    for i in range(k, len(a)):
        window_sum += a[i]-a[i-k]
        max_sum = max(max_sum, window_sum)
    return max_sum
print("Max Sum Subarray:", max_sum_subarray([1, 3, 2, 6, 1, 4], 3))

#5. Sliding Window (Variable size)
def length_of_longest_substring(s: str) -> int:
    char_set = set()
    left = 0
    max_len = 0
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        char_set.add(s[right])
        max_len = max(max_len, right-left+1)
    return max_len

print("Length of Longest Substring:",length_of_longest_substring("abcabcbb"))

#6. Prefix Sums
def build_prefix_sum(a):
    prefix = [0] * len(a)
    prefix[0] = a[0]

    for i in range(1, len(a)):
        prefix[i] = prefix[i-1] + a[i]
    return prefix
arr = [2, 4, 1, 5, 3]
prefix = build_prefix_sum(arr) 
print("Prefix Sums:", prefix)

def max_subarray(nums):
    max_sum = 0
    current_sum = 0

    for num in nums:
        if current_sum < 0:
            current_sum = 0
        current_sum += num
        max_sum = max(max_sum, current_sum)
    return max_sum
print("Max Subarray:", max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))

