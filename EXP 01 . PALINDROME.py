def firstPalindrome(words):
    for word in words:
        if word == word[::-1]:
            return word
    return ""

# Test
print(firstPalindrome(["abc", "car", "ada", "racecar", "cool"]))  # ada