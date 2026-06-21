# Python Foundations

A collection of Python functions written as personal learning exercises. Each function lives in `functions/` as its own file.

## Functions

| Function | File | Description |
|---|---|---|
| `is_palindrome(s)` | `functions/is_palindrome.py` | Returns `True` if string `s` reads the same forwards and backwards, `False` otherwise |
| `function(s, w)` | `functions/count_word.py` | Counts how many times word `w` appears in sentence `s` |
| `remove_duplicates(l)` | `functions/remove_duplicates.py` | Returns a new list with duplicate values removed, preserving order |
| `reverse_list(l)` | `functions/reverse_list.py` | Returns a new list with the elements of `l` in reverse order |
| `common_elements(l_1, l_2)` | `functions/common_elements.py` | Returns a list of elements that appear in both `l_1` and `l_2` |
| `capitalize_words(s)` | `functions/capitalize_words.py` | Capitalizes each word in string `s` and returns the result |
| `count_even_odd(l)` | `functions/count_even_odd.py` | Returns a tuple `(even_count, odd_count)` for the numbers in list `l` |

## Running

```bash
python main.py
```

## Structure

```
python-foundations/
├── functions/
│   ├── __init__.py
│   ├── is_palindrome.py
│   ├── count_word.py
│   ├── remove_duplicates.py
│   ├── reverse_list.py
│   ├── common_elements.py
│   ├── capitalize_words.py
│   └── count_even_odd.py
├── main.py
├── .gitignore
└── README.md
```
