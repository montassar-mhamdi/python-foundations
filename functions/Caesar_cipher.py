# # def caesar_cipher(s , shift ):
# #     caesar = ""
# #     for char in s:
# #         if char.isalpha() :
# #             caesar = caesar + chr((ord(char)-ord('a') + shift) % 26 + ord('a'))
# #         else :
# #             caesar = caesar + char
# #     return caesar
# # print(caesar_cipher("hello world",3))
# # print(caesar_cipher("xyz", 3))   # should wrap around to "abc"
# # print(caesar_cipher("hello", 0)) # shift 0, should stay "hello"
#
#
# def password_strength_checker(password):
#     has_upper = False
#     has_digit = False
#     has_special = False
#
#     for char in password:
#         if char.isupper():
#             has_upper = True
#         if char.isdigit():
#             has_digit = True
#         if not char.isalpha() and not char.isdigit():
#             has_special = True
#
#     if len(password) < 8:
#         return "weak"
#     elif has_upper and has_digit and has_special:
#         return "strong"
#     else:
#         return "medium"
#
# print(password_strength_checker("hello"))        # weak
# print(password_strength_checker("helloworld"))   # medium
# print(password_strength_checker("Hello@123"))    # strong


def countfynction(s):
    count_v = 0
    count_c = 0
    for c in s :
        if c in 'aeiou':
            count_v += 1
        elif c.isalpha():
            count_c +=  1
    return count_v ,count_c

print(countfynction('montassar'))
print(countfynction("hello world"))
