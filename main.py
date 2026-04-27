"""
Problem:
    Longest Substring Without Repeating Characters: Given a string, write a function to       find the length of the longest substring without repeating characters.
Input: s = "abcabcbb"
Output: 3 (substring "abc")


Input: s = "bbbbb"
Output: 1 (substring "b")


Input: s = "pwwkew"
Output: 3 (substring "wke")
"""

def substring(string):
    max_length = 0
    for i in range(len(string)):
        seen = set()
        for char in string[i:]:
            if char not in seen:
                seen.add(char)
            else:
                if len(seen) > max_length:
                    max_length = len(seen)
                break
    return max_length

def substring(string):
    seen = {}
    max_length = 0
    left_bound = 0
    for i in range(len(string)):
        char = string[i]
        if char not in seen or left_bound > seen[char]:
            seen[char] = i
        else:
            if i - left_bound > max_length:
                max_length = i - left_bound
            left_bound = seen[char] + 1
            seen[char] = i
    if len(string) - left_bound > max_length:
        max_length = len(string) - left_bound
    return max_length


print(substring("abcabcbb"))
print(substring("bbbbb"))
print(substring("pwwkek"))
print(substring(""))
