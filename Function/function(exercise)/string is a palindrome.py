def check_palindrome(word):
    if word==word[::-1]:
        return ("palindrome")
    else:
        ("not a palindrome")
print(check_palindrome("racecar"))