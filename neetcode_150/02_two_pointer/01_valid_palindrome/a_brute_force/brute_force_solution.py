class BruteForceSolution:
    def isPalindrome(self, s: str) -> bool:
        clean_string = ''
        for char in s:
            if char.isalnum():
                clean_string += char.lower()
        reversed_string = ''
        for char in clean_string:
            reversed_string = char + reversed_string
        return clean_string == reversed_string
