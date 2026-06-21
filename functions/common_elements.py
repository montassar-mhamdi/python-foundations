def common_elements(l_1, l_2):
    """Return a list of elements that appear in both l_1 and l_2."""
    s = []
    for item in l_1:
        if item in l_2:
            s.append(item)
    return s
