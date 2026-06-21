def remove_duplicates(l):
    """Return a new list with duplicate values removed, preserving order."""
    new_arr = []
    for item in l :
        if item not in new_arr :
            new_arr.append(item)
    return new_arr
