'''
24 Write a function to find the longest substring without repeating characters.
'''

def longest_unique_substring(s: str) -> str:
    # Dictionary to store last seen index of each character
    last_seen = {}

    start = 0          # start index of current window
    max_len = 0        # length of best substring found
    max_start = 0      # start index of best substring

    for end in range(len(s)):          # end index moves forward
        ch = s[end]

        # If character repeated and inside current window
        if ch in last_seen and last_seen[ch] >= start:
            start = last_seen[ch] + 1  # move start after the previous occurrence

        # Update last seen position of the character
        last_seen[ch] = end

        # Update maximum substring length if needed
        current_len = end - start + 1
        if current_len > max_len:
            max_len = current_len
            max_start = start

    return s[max_start:max_start + max_len]


# ✅ Examples
print(longest_unique_substring("abcabcbb"))   # "abc"
print(longest_unique_substring("bbbbb"))      # "b"
print(longest_unique_substring("pwwkew"))     # "wke"
print(longest_unique_substring("dvdf"))       # "vdf"
