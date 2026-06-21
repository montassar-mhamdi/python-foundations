def is_palindrome(s):
    """Check if string s reads the same forwards and backwards. Returns True or False."""
    for i in range(len(s) // 2):
        if s[i] != s[len(s) - 1 - i]:
            return False
    return True
