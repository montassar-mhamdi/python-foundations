def count_even_odd(l):
    """Count even and odd numbers in list l. Returns a tuple (even_count, odd_count)."""
    count = 0
    count2=0
    for item in l :
        if item % 2 == 0:
            count +=1
        else :
            count2 +=1

    return count , count2
