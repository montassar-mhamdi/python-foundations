def reverse_list(l):
    """Return a new list with the elements of l in reverse order."""
    s = []
    for item in range (len(l)-1,-1,-1):
        s.append(l[item])
    return s
