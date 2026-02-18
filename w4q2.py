def is_palindrome(text):
    text = text.lower()  
    return text == text[::-1]

word = "amu"
print("Palindrome" if is_palindrome(word) else "Not a palindrome")
