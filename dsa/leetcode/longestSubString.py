def lenLongestSubString(s: str) -> int:

    used_chars = {}
    max_length = 0
    start = 0
    for end, char in enumerate(s):
        # If we've seen the char and it's inside our current window
        if char in used_chars and used_chars[char] >= start:
            # Move the start to just after the last occurrence
            start = used_chars[char] + 1
        else:
            # Update max_length if the current window is larger
            max_length = max(max_length, end - start + 1)

        # Update the last seen index of the character
        used_chars[char] = end

    return max_length


print(lenLongestSubString("abcabcbb"))
print(lenLongestSubString("pwwkew"))
