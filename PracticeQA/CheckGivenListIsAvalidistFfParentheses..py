def is_valid_parentheses(s: str) -> bool:
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for ch in s:
        # If opening bracket -> push to stack
        if ch in "([{":
            stack.append(ch)

        # If closing bracket -> check top of stack
        elif ch in ")]}":
            if not stack:  # nothing to match
                return False

            top = stack.pop()
            if pairs[ch] != top:  # mismatch
                return False

    # At end, stack must be empty
    return len(stack) == 0


# ✅ Examples
print(is_valid_parentheses("()"))        # True
print(is_valid_parentheses("()[]{}"))    # True
print(is_valid_parentheses("(]"))        # False
print(is_valid_parentheses("([)]"))      # False
print(is_valid_parentheses("{[]}"))      # True
print(is_valid_parentheses("((("))       # False
