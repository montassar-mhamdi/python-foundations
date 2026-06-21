def function(s, w):
    """Count how many times word w appears in sentence s. Returns an integer."""
    count = 0
    array = s.split()
    for i in array :
        if w == i :
            count=count+1
    return count
