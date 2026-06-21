from functions import (
    is_palindrome,
    function,
    remove_duplicates,
    reverse_list,
    common_elements,
    capitalize_words,
    count_even_odd,
)

# is_palindrome
print(is_palindrome('radar'))
print(is_palindrome('hello'))
print(is_palindrome('abba'))
print(is_palindrome('abca'))

# function (word count)
sentence = "i love python and python is great"
print(function(sentence, "love"))
print(function(sentence, "python"))

# remove_duplicates
arr = [1, 2, 2, 3, 4, 4, 4, 5]
print(remove_duplicates(arr))

# reverse_list
print(reverse_list([1, 2, 3, 4, 5]))
print(reverse_list([]))

# common_elements
print(common_elements([1, 2, 3, 4, 5], [4, 5, 6, 7, 8]))
print(common_elements([1, 2], [5, 6]))

# capitalize_words
print(capitalize_words("hello"))

# count_even_odd
print(count_even_odd([1, 2, 3, 4, 5, 6]))
print(count_even_odd([]))
