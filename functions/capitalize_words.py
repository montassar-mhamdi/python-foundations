def capitalize_words(s):
    """Capitalize each word in string s and return the result as a joined string."""
    s = []
    new_2_array = []
    s = s.split()
    for word in s:
        new_2_array.append(word.capitalize())
    return " ".join(new_2_array)
